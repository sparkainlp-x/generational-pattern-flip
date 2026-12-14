# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Scored run v0.5.0, seed 909. Robustness seed 1010 via
argv, kept out of the package. Writes results_v0.5.0.json/.md
for the scored seed; prints summary for any seed."""

import json
import sys
from multiprocessing import Pool

import numpy as np

import genflip as gf
import selfknow as sk
import superintel as si

POP_A, POP_B, GENS = 192, 256, 200
TRAUMA_GEOS = ("single", "linked2", "unlinked2",
               "linked3", "unlinked3")


def _block(args):
    seed, which = args
    if which == "a":
        return si.run_block_a(seed, pop=POP_A, gens=GENS)
    return si.run_block_b(seed, pop=POP_B, gens=GENS)


def _r(x, nd=4):
    return None if x is None else round(float(x), nd)


def analyse(seed):
    with Pool(2) as pool:
        A, B = pool.map(_block, [(seed, "a"), (seed, "b")])

    arms_a = {}
    for name, r in A.items():
        ci, weak = r["ci_traj"], r["weak_traj"]
        eu = si.eureka_stats(ci, weak)
        arms_a[name] = {
            "ci_g0": _r(ci[:, 0].mean()), "ci_g100": _r(ci[:, 100].mean()),
            "ci_g200": _r(ci[:, 200].mean()),
            "gain_g0_g200": _r(ci[:, 200].mean() - ci[:, 0].mean()),
            "weak_g200": _r(weak[:, 200].mean()),
            "flipped_frac_g200": _r(np.mean(weak[:, 200] <= 1)),
            "eureka_rate": _r(eu["rate_per_lineage"]),
            "eureka_frac_any": _r(eu["frac_lineages_any"]),
            "eureka_mean_size": _r(eu["mean_size"]),
            "eureka_median_gen": _r(eu["median_gen"], 1),
            "eureka_weak_before": _r(eu["mean_weak_before"]),
            "eureka5_rate": _r(eu["rate5_per_lineage"]),
        }

    def ci200(geo, tr="combined"):
        return A[f"{geo}__{tr}"]["ci_traj"][:, 200]

    def paired(a, b):
        return sk.paired_diff(a, b)

    linked_mean = (ci200("linked2") + ci200("linked3")) / 2
    e1 = paired(linked_mean, ci200("single"))
    e2_vals = ((ci200("linked2") - ci200("unlinked2"))
               + (ci200("linked3") - ci200("unlinked3"))) / 2
    e2 = {"mean": float(e2_vals.mean()),
          "se": float(e2_vals.std(ddof=1) / np.sqrt(len(e2_vals)))}
    e2["ci95"] = [e2["mean"] - 1.96 * e2["se"],
                  e2["mean"] + 1.96 * e2["se"]]

    eu_comb = np.mean([arms_a[f"{g}__combined"]["eureka_rate"]
                       for g in TRAUMA_GEOS])
    eu_none = np.mean([arms_a[f"{g}__none"]["eureka_rate"]
                       for g in TRAUMA_GEOS])
    eu_noshock = arms_a["no_shock__combined"]["eureka_rate"]

    # Rank dynamics in pooled combined population.
    geos = list(TRAUMA_GEOS) + ["no_shock"]
    rank = {}
    for g in (10, 50, 100, 200):
        pooled = np.concatenate(
            [A[f"{geo}__combined"]["ci_traj"][:, g] for geo in geos])
        order = np.argsort(np.argsort(pooled))
        pct = order / (len(pooled) - 1)
        rank[g] = {geo: float(pct[i * POP_A:(i + 1) * POP_A].mean())
                   for i, geo in enumerate(geos)}
    trauma_rank = {g: float(np.mean([rank[g][geo]
                                     for geo in TRAUMA_GEOS]))
                   for g in rank}
    noshock_med = np.median(ci200("no_shock"))
    overtake = {geo: float(np.mean(ci200(geo) > noshock_med))
                for geo in TRAUMA_GEOS}

    arms_b = {}
    for name, r in B.items():
        ci = r["ci_traj"]
        mean_traj = ci.mean(axis=0)
        reach = np.where(mean_traj >= 0.60)[0]
        arms_b[name] = {
            "ci_g100": _r(ci[:, 100].mean()),
            "ci_g200": _r(ci[:, 200].mean()),
            "auc": _r(mean_traj.mean()),
            "dose_total": _r(r["mean_dose_total"], 3),
            "auc_per_dose": _r(mean_traj.mean()
                               / r["mean_dose_total"], 5),
            "gens_to_ci060": int(reach[0]) if len(reach) else None,
            "diversity_final": _r(r["diversity_final"]),
            "best_ci_g200": _r(ci[:, 200].max()),
        }

    iu = arms_b["independent__uniform__healthy"]
    tu = arms_b["tournament__uniform__healthy"]
    sh = arms_b["tournament__uniform__shuffled"]
    tourney_aucs = [arms_b[f"tournament__{a}__healthy"]["auc"]
                    for a in ("uniform", "reward", "need")]

    claims = {
        "E1_challenge_bonus": {
            "value": _r(e1["mean"]), "ci95": [_r(x) for x in e1["ci95"]],
            "bar": ">= 0.010", "pass": bool(e1["mean"] >= 0.010)},
        "E2_linked_vs_unlinked": {
            "value": _r(e2["mean"]), "ci95": [_r(x) for x in e2["ci95"]],
            "bar": ">= 0.015", "pass": bool(e2["mean"] >= 0.015)},
        "E3_eureka": {
            "combined_minus_none": _r(eu_comb - eu_none),
            "combined_minus_noshock": _r(eu_comb - eu_noshock),
            "bar": ">= 0.5 and >= 2.0",
            "pass": bool(eu_comb - eu_none >= 0.5
                         and eu_comb - eu_noshock >= 2.0)},
        "E4_rank_mobility": {
            "trauma_rank_g200_minus_g10":
                _r(trauma_rank[200] - trauma_rank[10]),
            "linked2_overtake_frac": _r(overtake["linked2"]),
            "bar": ">= 0.10 and >= 0.15",
            "pass": bool(trauma_rank[200] - trauma_rank[10] >= 0.10
                         and overtake["linked2"] >= 0.15)},
        "E5_competition_efficiency": {
            "auc_diff": _r(tu["auc"] - iu["auc"]),
            "dose_ratio": _r(tu["dose_total"] / iu["dose_total"], 4),
            "bar": "auc diff >= 0.05, dose within 1%",
            "pass": bool(tu["auc"] - iu["auc"] >= 0.05
                         and abs(tu["dose_total"] / iu["dose_total"]
                                 - 1) <= 0.01)},
        "E6_allocation": {
            "independent_need_minus_reward": _r(
                arms_b["independent__need__healthy"]["auc"]
                - arms_b["independent__reward__healthy"]["auc"]),
            "tournament_spread": _r(max(tourney_aucs)
                                    - min(tourney_aucs)),
            "bar": ">= 0.005 and <= 0.010",
            "pass": bool(
                arms_b["independent__need__healthy"]["auc"]
                - arms_b["independent__reward__healthy"]["auc"]
                >= 0.005
                and max(tourney_aucs) - min(tourney_aucs) <= 0.010)},
        "E7_diversity_cost": {
            "tournament_diversity": tu["diversity_final"],
            "independent_diversity": iu["diversity_final"],
            "bar": "tournament <= 0.3 x independent",
            "pass": bool(tu["diversity_final"]
                         <= 0.3 * iu["diversity_final"])},
        "E8_null_under_competition": {
            "shuffled_minus_healthy_tournament": _r(
                sh["ci_g200"] - tu["ci_g200"]),
            "shuffled_minus_independent_healthy": _r(
                sh["ci_g200"] - iu["ci_g200"]),
            "bar": "<= -0.020 and >= +0.020",
            "pass": bool(sh["ci_g200"] - tu["ci_g200"] <= -0.020
                         and sh["ci_g200"] - iu["ci_g200"] >= 0.020)},
    }
    score = sum(c["pass"] for c in claims.values())
    return {
        "version": "0.5.0", "seed": seed,
        "score": f"{score}/8",
        "claims": claims,
        "block_a": arms_a, "block_b": arms_b,
        "rank_percentile": {str(g): {k: _r(v) for k, v in r.items()}
                            for g, r in rank.items()},
        "overtake_frac_vs_noshock_median_g200":
            {k: _r(v) for k, v in overtake.items()},
        "geometry_g0": {
            geo: {"weak": int(gf.weak_counts(pat[None])[0]),
                  "hamming": int((pat != gf.founder_pattern()).sum()),
                  "walls": int(sk.wall_counts(pat[None])[0])}
            for geo, pat in si.GEOMETRIES.items()},
    }


def write_md(res, path):
    c = res["claims"]
    lines = [
        "<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
        "<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->",
        "",
        "# Results v0.5.0 — Linked traumas, eureka, rank, "
        "rewards + competition",
        "",
        f"Seed {res['seed']}. Score: **{res['score']} claims PASS** "
        "(" + ", ".join(
            f"{k.split('_')[0]} {'PASS' if v['pass'] else 'FAIL'}"
            for k, v in c.items()) + ").",
        "Preregistration: `prereg_v0.5.0.md` (frozen BEFORE measuring).",
        "",
        "## Headline contrasts",
        "",
        f"- E1 challenge bonus (linked mean - single, combined "
        f"CI200): {c['E1_challenge_bonus']['value']:+.4f} "
        f"95% CI {c['E1_challenge_bonus']['ci95']} (bar >= 0.010)",
        f"- E2 linked vs unlinked: "
        f"{c['E2_linked_vs_unlinked']['value']:+.4f} "
        f"95% CI {c['E2_linked_vs_unlinked']['ci95']} (bar >= 0.015)",
        f"- E3 eureka: combined-none "
        f"{c['E3_eureka']['combined_minus_none']:+.3f}/lineage, "
        f"combined-no_shock "
        f"{c['E3_eureka']['combined_minus_noshock']:+.3f}",
        f"- E4 rank: trauma rank g200-g10 "
        f"{c['E4_rank_mobility']['trauma_rank_g200_minus_g10']:+.3f}, "
        f"linked2 overtake fraction "
        f"{c['E4_rank_mobility']['linked2_overtake_frac']:.3f}",
        f"- E5 competition AUC diff "
        f"{c['E5_competition_efficiency']['auc_diff']:+.4f} at dose "
        f"ratio {c['E5_competition_efficiency']['dose_ratio']}",
        f"- E6 allocation: independent need-reward "
        f"{c['E6_allocation']['independent_need_minus_reward']:+.4f}, "
        f"tournament spread {c['E6_allocation']['tournament_spread']:.4f}",
        f"- E7 diversity: tournament "
        f"{c['E7_diversity_cost']['tournament_diversity']} vs "
        f"independent {c['E7_diversity_cost']['independent_diversity']}",
        f"- E8 null: shuffled-healthy tournament "
        f"{c['E8_null_under_competition']['shuffled_minus_healthy_tournament']:+.4f}, "
        f"shuffled-independent "
        f"{c['E8_null_under_competition']['shuffled_minus_independent_healthy']:+.4f}",
        "",
        "## Block A — geometry x treatment (pop 192, g200)",
        "",
        "| arm | CI g0 | CI g100 | CI g200 | gain | weak | "
        "flipped | eureka/lineage | eureka size | median gen |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for name, a in res["block_a"].items():
        lines.append(
            f"| {name} | {a['ci_g0']:.3f} | {a['ci_g100']:.3f} | "
            f"{a['ci_g200']:.3f} | {a['gain_g0_g200']:+.3f} | "
            f"{a['weak_g200']:.2f} | {a['flipped_frac_g200']:.3f} | "
            f"{a['eureka_rate']:.2f} | "
            f"{a['eureka_mean_size'] if a['eureka_mean_size'] is not None else '-'} | "
            f"{a['eureka_median_gen'] if a['eureka_median_gen'] is not None else '-'} |")
    lines += ["", "## Rank percentile (pooled combined)", "",
              "| geometry | g10 | g50 | g100 | g200 | overtake g200 |",
              "|---|---|---|---|---|---|"]
    for geo in list(TRAUMA_GEOS) + ["no_shock"]:
        r = res["rank_percentile"]
        ov = res["overtake_frac_vs_noshock_median_g200"].get(geo, "-")
        lines.append(f"| {geo} | {r['10'][geo]:.3f} | {r['50'][geo]:.3f} "
                     f"| {r['100'][geo]:.3f} | {r['200'][geo]:.3f} | {ov} |")
    lines += ["", "## Block B — rewards + competition (pop 256, "
              "linked2 start)", "",
              "| arm | CI g100 | CI g200 | AUC | dose | AUC/dose | "
              "gens to 0.60 | diversity | best CI |",
              "|---|---|---|---|---|---|---|---|---|"]
    for name, b in res["block_b"].items():
        lines.append(
            f"| {name} | {b['ci_g100']:.3f} | {b['ci_g200']:.3f} | "
            f"{b['auc']:.3f} | {b['dose_total']:.2f} | "
            f"{b['auc_per_dose']:.5f} | {b['gens_to_ci060']} | "
            f"{b['diversity_final']:.3f} | {b['best_ci_g200']:.3f} |")
    lines += ["", "## Honest limits", "",
              "Classical toy only. \"Trauma\", \"super intelligence\", "
              "\"eureka\", \"self-knowing\", \"crystallize\", \"reward\", "
              "\"competition\", \"rank\" are metaphors for "
              "pattern-copying dynamics. NO claims about real trauma, "
              "intelligence, consciousness, or psychology. Geometries "
              "matched on weak count only; healthy reference is the "
              "exact founder pattern (information-carrying control); "
              "tournament selection copies whole patterns.", ""]
    with open(path, "w") as fh:
        fh.write("\n".join(lines))


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 909
    res = analyse(seed)
    print(json.dumps({"seed": seed, "score": res["score"],
                      "claims": res["claims"]}, indent=1))
    if seed == 909:
        with open("results_v0.5.0.json", "w") as fh:
            json.dump(res, fh, indent=1, sort_keys=True)
            fh.write("\n")
        write_md(res, "results_v0.5.0.md")
        print("wrote results_v0.5.0.json/.md")
