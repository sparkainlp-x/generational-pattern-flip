# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run generational-pattern-flip v0.4.0 (see prereg_v0.4.0.md).

Usage: python run_v040.py [--seed 707] [--out-prefix results_v0.4.0]
Scored seed 707 writes results_v0.4.0.json/.md in the package;
robustness seed 808 must be written outside the package.
Blocks run in parallel (2 workers); assembly is deterministic.
"""

import argparse
import json
import os
from multiprocessing import Pool

for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS",
             "MKL_NUM_THREADS"):
    os.environ.setdefault(_var, "1")

import numpy as np

import resonance as rz
import selfknow as sk


def evaluate(seed):
    jobs = [(seed, block, rz.BLOCKS[block][0], rz.BLOCKS[block][1])
            for block in rz.BLOCKS]
    with Pool(2) as pool:
        results = pool.map(rz.run_block, jobs)
    out = {block: r for (_, block, _, _), r in zip(jobs, results)}

    def ci(block, arm, g):
        return out[block][arm]["snapshots"][g]["ci"]

    def mean_ci(block, arm, g):
        return float(ci(block, arm, g).mean())

    paired = {}

    def add(key, a, b):
        paired[key] = sk.paired_diff(a, b)

    # Duty block, g128.
    for a, b in [("duty25_L16_amp060", "duty75_L48_amp020"),
                 ("duty25_L16_amp060", "duty50_L32_amp030"),
                 ("duty50_L32_amp030", "duty75_L48_amp020"),
                 ("on32_duty25_amp060", "duty25_L16_amp060"),
                 ("on32_duty25_amp060", "steady015"),
                 ("duty50_L32_amp030", "steady015"),
                 ("steady030", "duty50_L32_amp030"),
                 ("block32_then_off", "flipped_only"),
                 ("shuffled_duty50", "flipped_only")]:
        add(f"duty_{a}_minus_{b}", ci("duty", a, 128),
            ci("duty", b, 128))

    # Finer block: g100 vs cycle-complete horizon diffs.
    finer = {}
    for t in rz.FINER_DWELLS:
        h = rz.FINER_HORIZON[t]
        d_h = sk.paired_diff(ci("finer", f"flick_T{t}", h),
                             ci("finer", "steady015", h))
        d_100 = sk.paired_diff(ci("finer", f"flick_T{t}", 100),
                               ci("finer", "steady015", 100))
        pa = sk.paired_diff(
            out["finer"][f"flick_T{t}"]["ci_phase_avg"][h],
            out["finer"]["steady015"]["ci_phase_avg"][h])
        finer[f"T{t}"] = {"horizon": h, "diff_horizon": d_h,
                          "diff_g100": d_100,
                          "diff_phase_avg": pa,
                          "ci_horizon": mean_ci("finer",
                                                f"flick_T{t}", h),
                          "ci_g100": mean_ci("finer",
                                             f"flick_T{t}", 100)}
        paired[f"finer_T{t}_horizon_minus_steady"] = d_h
        paired[f"finer_T{t}_g100_minus_steady"] = d_100

    # Surface interior-ridge margins per amplitude row, g128.
    surface = {}
    for amp in rz.SURFACE_AMPS:
        curve = {t: mean_ci("surface", f"flick_amp{amp:.2f}_T{t}",
                            128)
                 for t in rz.SURFACE_DWELLS}
        interior_t = max((2, 4, 8, 16), key=lambda t: curve[t])
        surface[f"amp{amp:.2f}"] = {
            "curve": {f"T{t}": curve[t] for t in curve},
            "steady_dose": mean_ci(
                "surface", f"steady_dose{amp / 2:.3f}", 128),
            "interior_t": interior_t,
            "margin_vs_T1": curve[interior_t] - curve[1],
            "margin_vs_T32": curve[interior_t] - curve[32],
        }

    # Timescale curves, g128.
    timescale = {}
    for sname in rz.TIMESCALE_SETTINGS:
        curve = {t: mean_ci("timescale", f"{sname}_flick_T{t}", 128)
                 for t in rz.TIMESCALE_DWELLS}
        flick_mean = np.mean(
            [ci("timescale", f"{sname}_flick_T{t}", 128)
             for t in (1, 4, 16)], axis=0)
        d = sk.paired_diff(flick_mean,
                           ci("timescale", f"{sname}_steady", 128))
        paired[f"timescale_{sname}_flick_mean_minus_steady"] = d
        interior_t = max((4, 16), key=lambda t: curve[t])
        timescale[sname] = {
            "steady": mean_ci("timescale", f"{sname}_steady", 128),
            "curve": {f"T{t}": curve[t] for t in curve},
            "flick_mean_minus_steady": d,
            "interior_t": interior_t,
            "margin_vs_T1": curve[interior_t] - curve[1],
            "margin_vs_T32": curve[interior_t] - curve[32],
        }

    # Lived block, g128.
    lived_mean = np.mean([ci("lived", f"lived_T{t}", 128)
                          for t in (1, 4, 16)], axis=0)
    add("lived_mean_T1_4_16_minus_never", lived_mean,
        ci("lived", "lived_never", 128))
    add("lived_T64_minus_mean_T1_4_16", ci("lived", "lived_T64", 128),
        lived_mean)
    add("lived_mean_T1_4_16_minus_fixed", lived_mean,
        ci("lived", "fixed_founder", 128))
    add("lived_steady_shuffled_minus_flipped",
        ci("lived", "steady_shuffled", 128),
        ci("lived", "flipped_only", 128))

    # C2 resolution, g100, pop 1024.
    c2_mean = np.mean([ci("c2", f"flick_dose_T{t}", 100)
                       for t in rz.C2_DWELLS], axis=0)
    add("c2_flick_mean_minus_steady", c2_mean,
        ci("c2", "steady015", 100))
    for t in rz.C2_DWELLS:
        add(f"c2_flick_T{t}_minus_steady",
            ci("c2", f"flick_dose_T{t}", 100),
            ci("c2", "steady015", 100))

    # D8 best legitimate dose-matched configuration.
    candidates = {}
    for arm in ("duty25_L16_amp060", "duty50_L32_amp030",
                "duty75_L48_amp020", "on32_duty25_amp060"):
        candidates[f"duty:{arm}"] = sk.paired_diff(
            ci("duty", arm, 128), ci("duty", "steady015", 128))
    for t in rz.SURFACE_DWELLS:
        candidates[f"surface:flick_amp0.30_T{t}"] = sk.paired_diff(
            ci("surface", f"flick_amp0.30_T{t}", 128),
            ci("surface", "steady_dose0.150", 128))
    for t in rz.FINER_DWELLS:
        candidates[f"finer:flick_T{t}@H{rz.FINER_HORIZON[t]}"] = \
            finer[f"T{t}"]["diff_horizon"]
    for t in rz.LIVED_REFRESH:
        candidates[f"lived:lived_T{t}"] = sk.paired_diff(
            ci("lived", f"lived_T{t}", 128),
            ci("lived", "fixed_founder", 128))
    for t in rz.TIMESCALE_DWELLS:
        candidates[f"timescale:base_flick_T{t}"] = sk.paired_diff(
            ci("timescale", f"base_flick_T{t}", 128),
            ci("timescale", "base_steady", 128))
    best_name = max(candidates, key=lambda k: candidates[k]["mean"])
    best = {"name": best_name, "gain": candidates[best_name],
            "candidates": candidates}

    # Frozen claims D1-D8 (prereg_v0.4.0.md).
    d1 = bool(finer["T32"]["diff_g100"]["mean"]
              - finer["T32"]["diff_horizon"]["mean"] >= 0.015
              and paired["duty_duty25_L16_amp060_minus_"
                         "duty75_L48_amp020"]["mean"] >= 0.005)
    d2 = bool(any(s["margin_vs_T1"] >= 0.010
                  and s["margin_vs_T32"] >= 0.010
                  for s in surface.values()))
    peaks = {sname: s["interior_t"]
             for sname, s in timescale.items()
             if s["margin_vs_T1"] >= 0.010
             and s["margin_vs_T32"] >= 0.010}
    d3 = bool(len(set(peaks.values())) >= 2)
    c2 = paired["c2_flick_mean_minus_steady"]
    d4 = bool(c2["ci95"][0] > 0 or c2["ci95"][1] < 0
              or (c2["ci95"][0] >= -0.004
                  and c2["ci95"][1] <= 0.004))
    duty_means = {arm: mean_ci("duty", arm, 128) for arm in
                  ("duty25_L16_amp060", "duty50_L32_amp030",
                   "duty75_L48_amp020")}
    d5 = bool(duty_means["duty25_L16_amp060"]
              >= duty_means["duty50_L32_amp030"]
              >= duty_means["duty75_L48_amp020"]
              and duty_means["duty25_L16_amp060"]
              - duty_means["duty75_L48_amp020"] >= 0.005)
    d6 = bool(paired["lived_mean_T1_4_16_minus_never"]["mean"]
              >= 0.020
              and paired["lived_T64_minus_mean_T1_4_16"]["mean"]
              <= -0.010
              and paired["lived_mean_T1_4_16_minus_fixed"]["mean"]
              <= -0.010)
    d7 = bool(paired["duty_shuffled_duty50_minus_flipped_only"]
              ["mean"] <= 0.005
              and paired["lived_steady_shuffled_minus_flipped"]
              ["mean"] <= 0.005)
    d8 = bool(best["gain"]["mean"] >= 0.012)
    claims = {"D1": d1, "D2": d2, "D3": d3, "D4": d4,
              "D5": d5, "D6": d6, "D7": d7, "D8": d8}
    score = f"{sum(claims.values())}/{len(claims)}"

    blocks = {}
    for block in rz.BLOCKS:
        pop, gens, checkpoints = rz.BLOCKS[block]
        arms = {}
        for arm, r in out[block].items():
            entry = {"ci_phase_avg": {
                str(b): float(v.mean())
                for b, v in r["ci_phase_avg"].items()}}
            if r["ref_diag"]:
                last_g = max(r["ref_diag"])
                entry["ref_last_refresh"] = {
                    "gen": last_g, **r["ref_diag"][last_g]}
            for g in checkpoints:
                s = r["snapshots"][g]
                entry[f"g{g}"] = {
                    "ci": float(s["ci"].mean()),
                    "ci_sd": float(s["ci"].std(ddof=1)),
                    "fidelity": float(s["fidelity"].mean()),
                    "weak": float(s["weak"].mean()),
                    "walls": float(s["walls"].mean()),
                    "flipped_fraction": s["flipped_fraction"],
                }
            arms[arm] = entry
        blocks[block] = {"pop": pop, "gens": gens, "arms": arms}

    return {
        "version": "0.4.0",
        "seed": seed,
        "score": score,
        "claims": claims,
        "design": {
            "blocks": {b: {"pop": rz.BLOCKS[b][0],
                           "gens": rz.BLOCKS[b][1]}
                       for b in rz.BLOCKS},
            "mu_flip": rz.MU_FLIP,
            "surface_amps": list(rz.SURFACE_AMPS),
            "surface_dwells": list(rz.SURFACE_DWELLS),
            "finer_horizon": {str(k): v for k, v in
                              rz.FINER_HORIZON.items()},
            "timescale_settings": {
                k: list(v)
                for k, v in rz.TIMESCALE_SETTINGS.items()},
        },
        "blocks": blocks,
        "paired": paired,
        "finer": finer,
        "surface": surface,
        "timescale": timescale,
        "timescale_peaks": peaks,
        "best_config": best,
    }


def write_md(results, path):
    c = results["claims"]
    paired = results["paired"]
    finer = results["finer"]
    best = results["best_config"]
    c2 = paired["c2_flick_mean_minus_steady"]
    lines = [
        "<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
        "<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->",
        "",
        "# Results v0.4.0 — Hunt for resonance / explain the jump",
        "",
        f"Seed {results['seed']}. Score: **{results['score']} claims PASS** "
        f"({', '.join(k + ' ' + ('PASS' if v else 'FAIL') for k, v in c.items())}).",
        "Preregistration: `prereg_v0.4.0.md` (frozen BEFORE measuring).",
        "",
        "## Answer to Jean's question",
        "",
        "How to make 8/8? In v0.3.0, 8/8 would have required an",
        "interior dwell peak beating both T1 and T32 by >= 0.005.",
        "Bars were not moved and v0.3.0 was not re-scored. v0.4.0",
        "explored every legitimate resonance mechanism: duty cycle",
        "at long dwell, amplitude x period surface, finer dwells",
        "at cycle-complete horizons, intrinsic-timescale matching",
        "(kappa, sigma), lived-reference refresh rhythm, rhythm x",
        "noise, and a 4x-population resolution of C2. D2/D3 PASS",
        "only if resonance is actually found.",
        "",
        f"- Resonance on the surface (D2): "
        f"{'FOUND' if c['D2'] else 'absent everywhere explored'}.",
        f"- Timescale-matched moving peak (D3): "
        f"{'FOUND ' + str(results['timescale_peaks']) if c['D3'] else 'absent'}.",
        f"- T32 jump mechanism (D1): finer T32 diff vs steady "
        f"{finer['T32']['diff_g100']['mean']:+.4f} at g100 vs "
        f"{finer['T32']['diff_horizon']['mean']:+.4f} at cycle-complete "
        f"H{finer['T32']['horizon']}; duty25-duty75 "
        f"{paired['duty_duty25_L16_amp060_minus_duty75_L48_amp020']['mean']:+.4f}. "
        f"{'Finite-horizon dose/phase imbalance plus amplitude concentration, not dwell resonance.' if c['D1'] else 'Artifact reading not confirmed at frozen margins.'}",
        f"- C2 resolved (D4): flick T1-16 mean - steady "
        f"{c2['mean']:+.4f}, 95% CI [{c2['ci95'][0]:+.4f}, "
        f"{c2['ci95'][1]:+.4f}] at pop 1024.",
        f"- Best legitimate dose-matched configuration (D8): "
        f"{best['name']}, gain {best['gain']['mean']:+.4f} over "
        f"same-block steady (best-of-set, selection bias disclosed).",
        "",
    ]
    for block in rz.BLOCKS:
        b = results["blocks"][block]
        gens = rz.BLOCKS[block][2]
        primary = 100 if block == "c2" else (
            256 if block == "finer" else 128)
        lines += [f"## Block {block} (pop {b['pop']}, "
                  f"gens {b['gens']})", "",
                  "| arm | " + " | ".join(f"CI g{g}" for g in gens)
                  + " | weak | flipped frac |",
                  "|---|" + "---|" * (len(gens) + 2)]
        for arm, entry in sorted(b["arms"].items()):
            cells = " | ".join(f"{entry[f'g{g}']['ci']:.3f}"
                               for g in gens)
            lines.append(
                f"| {arm} | {cells} | "
                f"{entry[f'g{primary}']['weak']:.2f} | "
                f"{entry[f'g{primary}']['flipped_fraction']:.3f} |")
        lines.append("")
    lines += ["## Surface interior-ridge margins (g128)", ""]
    for amp, s in results["surface"].items():
        curve = " ".join(f"T{t} {v:.3f}"
                         for t, v in s["curve"].items())
        lines.append(
            f"- {amp}: {curve} (steady dose {s['steady_dose']:.3f}; "
            f"interior T{s['interior_t']} margins "
            f"{s['margin_vs_T1']:+.3f}/{s['margin_vs_T32']:+.3f})")
    lines += ["", "## Finer dwells: g100 vs cycle horizon", ""]
    for t, f in finer.items():
        lines.append(
            f"- {t}: g100 diff {f['diff_g100']['mean']:+.4f}, "
            f"H{f['horizon']} diff {f['diff_horizon']['mean']:+.4f} "
            f"(SE {f['diff_horizon']['se']:.4f}), phase-avg diff "
            f"{f['diff_phase_avg']['mean']:+.4f}")
    lines += ["", "## Timescale curves (g128)", ""]
    for sname, s in results["timescale"].items():
        curve = " ".join(f"T{t} {v:.3f}"
                         for t, v in s["curve"].items())
        d = s["flick_mean_minus_steady"]
        lines.append(
            f"- {sname}: steady {s['steady']:.3f}, {curve}; "
            f"flick T1-16 mean - steady {d['mean']:+.4f} "
            f"(SE {d['se']:.4f})")
    lines += ["", "## Paired contrasts (headline)", ""]
    for key in sorted(paired):
        d = paired[key]
        lines.append(
            f"- {key}: {d['mean']:+.4f} (95% CI "
            f"[{d['ci95'][0]:+.4f}, {d['ci95'][1]:+.4f}])")
    lines += [
        "",
        "## Honest limits",
        "",
        "Classical toy only. \"Trauma\", \"self-knowing\",",
        "\"crystallize\", \"flick\", \"resonance\", \"lived",
        "reference\" are metaphors for pattern-copying dynamics.",
        "NO claims about real trauma, genetics, consciousness,",
        "or psychology. One lattice, one shock geometry, one",
        "flip rate. The healthy reference is the exact founder",
        "pattern (information-carrying control); the lived",
        "reference is population-best by weak/walls (no founder",
        "information) but selection is a designed mechanism.",
        "Amplitude rows above 0.30 carry higher dose; only",
        "within-row period contrasts are dose-matched. D8 is",
        "best-of-set with selection bias by construction.",
        "",
    ]
    with open(path, "w") as fh:
        fh.write("\n".join(lines))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=707)
    parser.add_argument("--out-prefix", default="results_v0.4.0")
    args = parser.parse_args()
    results = evaluate(args.seed)
    with open(f"{args.out_prefix}.json", "w") as fh:
        json.dump(results, fh, indent=2, sort_keys=True)
        fh.write("\n")
    write_md(results, f"{args.out_prefix}.md")
    print(results["score"], results["claims"])
    print("best", results["best_config"]["name"],
          results["best_config"]["gain"]["mean"])


if __name__ == "__main__":
    main()
