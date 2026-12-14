# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run generational-pattern-flip v0.3.0 (see prereg_v0.3.0.md).

Usage: python run_v030.py [--seed 505] [--out-prefix results_v0.3.0]
Scored seed 505 writes results_v0.3.0.json/.md in the package;
robustness seed 606 must be written outside the package.
"""

import argparse
import json

import numpy as np

import flick
import selfknow as sk

POP, GENS = 256, 200
FLICK_MAIN_TS = (1, 2, 4, 8, 16)


def evaluate(seed):
    out = flick.run_arms(seed, pop=POP, gens=GENS)

    def ci(arm, g=100):
        return out[arm]["snapshots"][g]["ci"]

    def curve_mean(prefix, ts, g=100):
        return np.mean([ci(f"{prefix}_T{t}", g) for t in ts], axis=0)

    flick_main = curve_mean("flick_dose", FLICK_MAIN_TS)
    peak_main = curve_mean("flick_peak", FLICK_MAIN_TS)
    tictac_main = curve_mean("tictac", flick.TICTAC_TS)
    shuffled_main = curve_mean("shuffled_flick", flick.SHUFFLED_TS)

    paired = {
        "steady_minus_flipped": sk.paired_diff(
            ci("steady"), ci("flipped_only")),
        "flick_dose_main_minus_steady": sk.paired_diff(
            flick_main, ci("steady")),
        "flick_dose_T32_minus_T1": sk.paired_diff(
            ci("flick_dose_T32"), ci("flick_dose_T1")),
        "tictac_main_minus_steady_mixed": sk.paired_diff(
            tictac_main, ci("steady_mixed")),
        "flick_dose_minus_peak_main": sk.paired_diff(
            flick_main, peak_main),
        "flick_peak_main_minus_steady": sk.paired_diff(
            peak_main, ci("steady")),
        "impulse_P16_minus_steady": sk.paired_diff(
            ci("impulse_P16"), ci("steady")),
        "shuffled_flick_minus_flipped": sk.paired_diff(
            shuffled_main, ci("flipped_only")),
    }
    for t in flick.FLICK_TS:
        paired[f"flick_dose_T{t}_minus_steady"] = sk.paired_diff(
            ci(f"flick_dose_T{t}"), ci("steady"))
    for t in flick.TICTAC_TS:
        paired[f"tictac_T{t}_minus_steady_mixed"] = sk.paired_diff(
            ci(f"tictac_T{t}"), ci("steady_mixed"))

    interior = max(float(ci(f"flick_dose_T{t}").mean())
                   for t in (2, 4, 8, 16))
    claims = {
        "C1": bool(0.56 <= ci("steady").mean() <= 0.63
                   and paired["steady_minus_flipped"]["mean"] >= 0.05),
        "C2": bool(paired["flick_dose_main_minus_steady"]["mean"]
                   >= 0.004),
        "C3": bool(interior >= float(ci("flick_dose_T1").mean()) + 0.005
                   and interior
                   >= float(ci("flick_dose_T32").mean()) + 0.005),
        "C4": bool(paired["flick_dose_T32_minus_T1"]["mean"] >= 0.010),
        "C5": bool(paired["tictac_main_minus_steady_mixed"]["mean"]
                   >= 0.004),
        "C6": bool(paired["flick_dose_minus_peak_main"]["mean"] >= 0.030
                   and paired["flick_peak_main_minus_steady"]["mean"]
                   <= -0.020),
        "C7": bool(paired["impulse_P16_minus_steady"]["mean"] >= 0.10
                   and ci("impulse_P16").mean() > ci("impulse_P8").mean()
                   > ci("impulse_P4").mean() > ci("steady").mean()),
        "C8": bool(paired["shuffled_flick_minus_flipped"]["mean"]
                   <= 0.005),
    }
    score = f"{sum(claims.values())}/{len(claims)}"

    arms = {}
    for name in flick.ARMS:
        r = out[name]
        entry = {"drift_51_100": r["drift_51_100"],
                 "stress_viability_g100":
                     float(r["stress_viability_g100"].mean()),
                 "ci_mean_85_100": float(r["ci_mean_85_100"].mean())}
        for g in (10, 50, 100, 200):
            s = r["snapshots"][g]
            entry[f"g{g}"] = {
                "ci": float(s["ci"].mean()),
                "ci_sd": float(s["ci"].std(ddof=1)),
                "fidelity": float(s["fidelity"].mean()),
                "weak": float(s["weak"].mean()),
                "walls": float(s["walls"].mean()),
                "flipped_fraction": s["flipped_fraction"],
                "patch_retention": s["patch_retention"],
            }
        arms[name] = entry

    return {
        "version": "0.3.0",
        "seed": seed,
        "score": score,
        "claims": claims,
        "design": {"pop": POP, "gens": GENS,
                   "a_self": flick.A_SELF,
                   "mu_flip": flick.MU_FLIP,
                   "flick_ts": list(flick.FLICK_TS),
                   "tictac_ts": list(flick.TICTAC_TS),
                   "impulse_ps": list(flick.IMPULSE_PS),
                   "stress_reps": flick.STRESS_REPS},
        "arms": arms,
        "paired": paired,
    }


def write_md(results, path):
    c = results["claims"]
    arms = results["arms"]
    paired = results["paired"]
    lines = [
        "<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
        "<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->",
        "",
        "# Results v0.3.0 — Crystallization rhythm (flick / tic-tac / time)",
        "",
        f"Seed {results['seed']}. Score: **{results['score']} claims PASS** "
        f"({', '.join(k + ' ' + ('PASS' if v else 'FAIL') for k, v in c.items())}).",
        "Preregistration: `prereg_v0.3.0.md` (frozen BEFORE measuring).",
        "",
        "Primary crystallization index CI = fidelity_to_founder "
        "- weak/48 - walls/144, endpoint generation 100, "
        "pop 256 paired lineages, steady a_self 0.15 baseline "
        "(v0.2.0 combined). T = dwell (half-period) in generations.",
        "",
        "## Arm table (g100)",
        "",
        "| arm | CI | CI 85-100 | CI g200 | fidelity | weak | walls | "
        "flipped frac | drift 51-100 | stress viability |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for name in flick.ARMS:
        a = arms[name]
        g = a["g100"]
        lines.append(
            f"| {name} | {g['ci']:.3f} | {a['ci_mean_85_100']:.3f} | "
            f"{a['g200']['ci']:.3f} | {g['fidelity']:.3f} | "
            f"{g['weak']:.2f} | {g['walls']:.1f} | "
            f"{g['flipped_fraction']:.3f} | {a['drift_51_100']:.4f} | "
            f"{a['stress_viability_g100']:.3f} |")
    lines += ["", "## CI(T) curves (g100 mean CI)", ""]
    for prefix, ts in (("flick_dose", flick.FLICK_TS),
                       ("flick_peak", flick.FLICK_TS),
                       ("tictac", flick.TICTAC_TS)):
        curve = " ".join(
            f"T{t} {arms[f'{prefix}_T{t}']['g100']['ci']:.3f}"
            for t in ts)
        lines.append(f"- {prefix}: {curve} "
                     f"(steady {arms['steady']['g100']['ci']:.3f}, "
                     f"steady_mixed "
                     f"{arms['steady_mixed']['g100']['ci']:.3f})")
    lines += ["", "## Paired contrasts (CI, g100)", ""]
    labels = [
        ("steady_minus_flipped", "steady - flipped_only (C1)"),
        ("flick_dose_main_minus_steady",
         "flick_dose T1-16 mean - steady (C2 rhythm)"),
        ("flick_dose_T32_minus_T1", "flick_dose T32 - T1 (C4 long dwell)"),
        ("tictac_main_minus_steady_mixed",
         "tictac mean - steady_mixed (C5 alternation)"),
        ("flick_dose_minus_peak_main",
         "flick_dose - flick_peak T1-16 mean (C6 dose)"),
        ("flick_peak_main_minus_steady",
         "flick_peak T1-16 mean - steady (C6)"),
        ("impulse_P16_minus_steady", "impulse_P16 - steady (C7)"),
        ("shuffled_flick_minus_flipped",
         "shuffled_flick mean - flipped_only (C8 null)"),
    ]
    for key, label in labels:
        d = paired[key]
        lines.append(
            f"- {label}: {d['mean']:+.4f} "
            f"(95% CI [{d['ci95'][0]:+.4f}, {d['ci95'][1]:+.4f}])")
    lines += [
        "",
        "## Honest limits",
        "",
        "Classical toy only. \"Trauma\", \"self-knowing\",",
        "\"crystallize\", \"flick\", \"tic-tac\" are metaphors for",
        "pattern-copying dynamics. NO claims about real trauma,",
        "genetics, consciousness, or psychology. One lattice, one",
        "shock geometry, one flip rate, one duty cycle (50%); the",
        "healthy reference is the exact founder pattern",
        "(information-carrying control, not a demonstrated",
        "physical mechanism). Impulse arms confound period with",
        "amplitude by construction. Finite-horizon dose/phase",
        "imbalance at large T is disclosed in the preregistration;",
        "phase-averaged CI 85-100 is in the arm table.",
        "",
    ]
    with open(path, "w") as fh:
        fh.write("\n".join(lines))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=505)
    parser.add_argument("--out-prefix", default="results_v0.3.0")
    args = parser.parse_args()
    results = evaluate(args.seed)
    with open(f"{args.out_prefix}.json", "w") as fh:
        json.dump(results, fh, indent=2, sort_keys=True)
        fh.write("\n")
    write_md(results, f"{args.out_prefix}.md")
    print(results["score"], results["claims"])


if __name__ == "__main__":
    main()
