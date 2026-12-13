# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run generational-pattern-flip v0.1.0 (see prereg_v0.1.0.md).

Usage: python run_v010.py [--seed 101] [--out-prefix results_v0.1.0]
Scored seed 101 writes results_v0.1.0.json/.md in the package;
robustness seed 202 must be written outside the package.
"""

import argparse
import json

import numpy as np

import genflip as gf


def evaluate(seed):
    rng = np.random.default_rng(seed)
    inh = gf.run_inheritance(rng, pop=192, gens=300)
    mech = gf.run_mechanisms(rng, pop=192, gens=200)
    stress = gf.run_stress_single(rng, trials=1024)
    group = gf.run_group_synergy(rng, groups=200)
    sel = gf.run_selection(rng, pop=384, gens=200, stress_every=10)

    founder_w = inh["founder"]["weak"]
    trauma_w = inh["trauma"]["weak"]
    scat_w = inh["scattered"]["weak"]
    hl_trauma = gf.excess_half_life(trauma_w, founder_w)
    hl_scat = gf.excess_half_life(scat_w, founder_w)
    excess_g100 = trauma_w[99] - founder_w[99]
    ratio = hl_trauma / hl_scat if hl_scat == hl_scat and hl_scat else float("nan")

    g100 = {arm: mech[arm][99] for arm in mech}
    group_via = [group[str(k)]["group_viability"]
                 for k in (0, 2, 4, 8, 16)]
    inversions = [group_via[i] - group_via[i + 1]
                   for i in range(len(group_via) - 1)]
    unflip0 = group["0"]["unflipped_member_viability"]
    unflip4 = group["4"]["unflipped_member_viability"]

    claims = {
        "C1": bool(excess_g100 >= 0.8 and 20 <= hl_trauma <= 200),
        "C2": bool(ratio == ratio and not (0.75 <= ratio <= 1.33)),
        "C3": bool(g100["targeted"] >= g100["none"] + 0.15),
        "C4": bool(g100["random"] <= g100["none"] + 0.05),
        "C5": bool(g100["majority"] <= g100["none"] - 0.10),
        "C6": bool(g100["recomb"] <= g100["none"] + 0.05),
        "C7": bool(stress["founder"] >= stress["trauma"] + 0.08
                   and stress["shuffled"] < stress["trauma"]),
        "C8": bool(group_via[-1] >= group_via[0] + 0.08
                   and max(inversions) <= 0.03),
        "C9": bool(unflip4 <= unflip0 + 0.02),
        "C10": bool(sel["stress"][99] >= sel["control"][99] + 0.05),
    }
    score = f"{sum(claims.values())}/{len(claims)}"

    def at(traj, gens=(1, 10, 50, 100, 200, 300)):
        return {str(g): traj[g - 1] for g in gens if g <= len(traj)}

    results = {
        "version": "0.1.0",
        "seed": seed,
        "score": score,
        "claims": claims,
        "inheritance": {
            "weak_at": {k: at(v["weak"]) for k, v in inh.items()},
            "patch_retention_at": {
                k: at(v["patch_retention"]) for k, v in inh.items()},
            "excess_weak_g100_trauma": excess_g100,
            "half_life_trauma": hl_trauma,
            "half_life_scattered": hl_scat,
            "half_life_ratio": ratio,
        },
        "mechanisms_flipped_fraction_at": {
            k: at(v, gens=(10, 50, 100, 200)) for k, v in mech.items()},
        "stress_viability": stress,
        "group_synergy": group,
        "selection_tag_fraction_at": {
            k: at(v, gens=(50, 100, 200)) for k, v in sel.items()},
    }
    return results


def write_md(results, path):
    c = results["claims"]
    inh = results["inheritance"]
    mech = results["mechanisms_flipped_fraction_at"]
    stress = results["stress_viability"]
    group = results["group_synergy"]
    sel = results["selection_tag_fraction_at"]
    lines = [
        "<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
        "<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->",
        "",
        "# Results v0.1.0 — Generational pattern flip",
        "",
        f"Seed {results['seed']}. Score: **{results['score']} claims PASS** "
        f"({', '.join(k + ' ' + ('PASS' if v else 'FAIL') for k, v in c.items())}).",
        "Preregistration: `prereg_v0.1.0.md` (frozen BEFORE measuring).",
        "",
        "## Inheritance",
        "",
        f"- Trauma excess weak count over founder at g100: "
        f"{inh['excess_weak_g100_trauma']:.3f}",
        f"- Excess half-life: trauma {inh['half_life_trauma']:.1f} gens, "
        f"scattered {inh['half_life_scattered']:.1f} gens, "
        f"ratio {inh['half_life_ratio']:.3f}",
        f"- Weak count at g1/50/100/300: trauma "
        f"{inh['weak_at']['trauma']['1']:.2f}/"
        f"{inh['weak_at']['trauma']['50']:.2f}/"
        f"{inh['weak_at']['trauma']['100']:.2f}/"
        f"{inh['weak_at']['trauma']['300']:.2f}; founder "
        f"{inh['weak_at']['founder']['1']:.2f}/"
        f"{inh['weak_at']['founder']['50']:.2f}/"
        f"{inh['weak_at']['founder']['100']:.2f}/"
        f"{inh['weak_at']['founder']['300']:.2f}; scattered "
        f"{inh['weak_at']['scattered']['1']:.2f}/"
        f"{inh['weak_at']['scattered']['50']:.2f}/"
        f"{inh['weak_at']['scattered']['100']:.2f}/"
        f"{inh['weak_at']['scattered']['300']:.2f}",
        f"- Patch retention (trauma lineage) g100/g300: "
        f"{inh['patch_retention_at']['trauma']['100']:.3f}/"
        f"{inh['patch_retention_at']['trauma']['300']:.3f}",
        "",
        "## Flipping mechanisms (flipped fraction, weak <= 1)",
        "",
    ]
    for arm in ("none", "targeted", "random", "recomb", "majority"):
        m = mech[arm]
        lines.append(f"- {arm}: g10 {m['10']:.3f}, g50 {m['50']:.3f}, "
                     f"g100 {m['100']:.3f}, g200 {m['200']:.3f}")
    lines += [
        "",
        "## Stress viability (single specimen)",
        "",
        f"- founder {stress['founder']:.3f}, trauma "
        f"{stress['trauma']:.3f}, scattered {stress['scattered']:.3f}, "
        f"shuffled {stress['shuffled']:.3f}",
        "",
        "## Group synergy (groups of 16, shared stress)",
        "",
    ]
    for k in ("0", "2", "4", "8", "16"):
        g = group[k]
        extra = ""
        if "unflipped_member_viability" in g:
            extra = (f", unflipped members "
                     f"{g['unflipped_member_viability']:.3f}")
        lines.append(f"- {k}/16 flipped: group viability "
                     f"{g['group_viability']:.3f}{extra}")
    lines += [
        "",
        "## Selection (flipped-tag fraction, 25% start)",
        "",
        f"- stress: g50 {sel['stress']['50']:.3f}, "
        f"g100 {sel['stress']['100']:.3f}, g200 {sel['stress']['200']:.3f}",
        f"- control: g50 {sel['control']['50']:.3f}, "
        f"g100 {sel['control']['100']:.3f}, "
        f"g200 {sel['control']['200']:.3f}",
        "",
        "## Honest limits",
        "",
        "Classical toy only. \"Trauma\", \"generations\", \"specimen\",",
        "\"synergy\", \"evolution\" are metaphors for pattern-copying",
        "dynamics. NO claims about real trauma, genetics, epigenetics,",
        "psychology, or human evolution. One lattice, one shock",
        "geometry, one operating point.",
        "",
    ]
    with open(path, "w") as fh:
        fh.write("\n".join(lines))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=101)
    parser.add_argument("--out-prefix", default="results_v0.1.0")
    args = parser.parse_args()
    results = evaluate(args.seed)
    with open(f"{args.out_prefix}.json", "w") as fh:
        json.dump(results, fh, indent=2, sort_keys=True)
        fh.write("\n")
    write_md(results, f"{args.out_prefix}.md")
    print(results["score"], results["claims"])


if __name__ == "__main__":
    main()
