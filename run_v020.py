# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run generational-pattern-flip v0.2.0 (see prereg_v0.2.0.md).

Usage: python run_v020.py [--seed 303] [--out-prefix results_v0.2.0]
Scored seed 303 writes results_v0.2.0.json/.md in the package;
robustness seed 404 must be written outside the package.
"""

import argparse
import json

import numpy as np

import selfknow as sk

POP, GENS = 512, 200


def evaluate(seed):
    out = sk.run_arms(seed, pop=POP, gens=GENS)

    def ci(arm, g=100):
        return out[arm]["snapshots"][g]["ci"]

    def snap(arm, g=100):
        return out[arm]["snapshots"][g]

    def stress(arm):
        return float(out[arm]["stress_viability_g100"].mean())

    d_comb_flip = sk.paired_diff(ci("combined_healthy"),
                                 ci("flipped_only"))
    d_comb_self = sk.paired_diff(ci("combined_healthy"),
                                 ci("self_healthy"))
    inter = sk.interaction(ci("combined_healthy"), ci("flipped_only"),
                           ci("self_healthy"), ci("trauma_only"))

    claims = {
        "C1": bool(d_comb_flip["mean"] >= 0.03),
        "C2": bool(d_comb_self["mean"] >= 0.015),
        "C3": bool(inter["mean"] > 0 and inter["ci95"][0] > 0),
        "C4": bool(snap("self_own")["weak"].mean()
                   >= snap("trauma_only")["weak"].mean() + 0.2
                   and snap("self_own")["flipped_fraction"]
                   <= snap("trauma_only")["flipped_fraction"] - 0.05),
        "C5": bool(stress("combined_healthy")
                   >= max(stress("flipped_only"),
                          stress("self_healthy")) - 0.005
                   and min(stress("flipped_only"),
                           stress("self_healthy"))
                   >= stress("trauma_only") + 0.01),
        "C6": bool(out["combined_healthy"]["drift_51_100"]
                   <= out["flipped_only"]["drift_51_100"] - 0.0001
                   and out["combined_healthy"]["drift_51_100"]
                   <= out["trauma_only"]["drift_51_100"]),
        "C7": bool(ci("self_healthy").mean()
                   >= ci("shuffled_ref").mean() + 0.04
                   and ci("shuffled_ref").mean()
                   <= ci("trauma_only").mean() + 0.03),
        "C8": bool(ci("self_healthy_hi").mean()
                   >= ci("self_healthy").mean() + 0.03
                   and ci("combined_healthy_hi").mean()
                   >= ci("combined_healthy").mean() + 0.02),
    }
    score = f"{sum(claims.values())}/{len(claims)}"

    arms = {}
    for name, r in out.items():
        entry = {"drift_51_100": r["drift_51_100"],
                 "stress_viability_g100":
                     float(r["stress_viability_g100"].mean())}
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

    results = {
        "version": "0.2.0",
        "seed": seed,
        "score": score,
        "claims": claims,
        "design": {"pop": POP, "gens": GENS,
                   "a_self_primary": sk.A_SELF_PRIMARY,
                   "a_self_high": sk.A_SELF_HIGH,
                   "mu_flip": sk.MU_FLIP,
                   "stress_reps": sk.STRESS_REPS},
        "arms": arms,
        "paired": {
            "combined_minus_flipped_ci_g100": d_comb_flip,
            "combined_minus_self_healthy_ci_g100": d_comb_self,
            "interaction_ci_g100": inter,
            "combined_own_minus_flipped_ci_g100": sk.paired_diff(
                ci("combined_own"), ci("flipped_only")),
            "combined_minus_no_shock_ci_g100": sk.paired_diff(
                ci("combined_healthy"), ci("no_shock")),
        },
    }
    return results


def write_md(results, path):
    c = results["claims"]
    arms = results["arms"]
    paired = results["paired"]
    inter = paired["interaction_ci_g100"]
    lines = [
        "<!-- SPDX-License-Identifier: AGPL-3.0-only -->",
        "<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->",
        "",
        "# Results v0.2.0 — Self-knowing x flipping",
        "",
        f"Seed {results['seed']}. Score: **{results['score']} claims PASS** "
        f"({', '.join(k + ' ' + ('PASS' if v else 'FAIL') for k, v in c.items())}).",
        "Preregistration: `prereg_v0.2.0.md` (frozen BEFORE measuring).",
        "",
        "Primary crystallization index CI = fidelity_to_founder "
        "- weak/48 - walls/144, endpoint generation 100, "
        "pop 512 paired lineages, a_self 0.15 (hi arms 0.30).",
        "",
        "## Arm table (g100)",
        "",
        "| arm | CI | fidelity | weak | walls | flipped frac | "
        "patch retention | drift 51-100 | stress viability |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for name in sk.ARMS:
        a = arms[name]
        g = a["g100"]
        lines.append(
            f"| {name} | {g['ci']:.3f} | {g['fidelity']:.3f} | "
            f"{g['weak']:.2f} | {g['walls']:.1f} | "
            f"{g['flipped_fraction']:.3f} | {g['patch_retention']:.3f} | "
            f"{a['drift_51_100']:.4f} | {a['stress_viability_g100']:.3f} |")
    d1 = paired["combined_minus_flipped_ci_g100"]
    d2 = paired["combined_minus_self_healthy_ci_g100"]
    d_own = paired["combined_own_minus_flipped_ci_g100"]
    d_ns = paired["combined_minus_no_shock_ci_g100"]
    lines += [
        "",
        "## Paired contrasts (CI, g100)",
        "",
        f"- combined_healthy - flipped_only: {d1['mean']:+.4f} "
        f"(95% CI [{d1['ci95'][0]:+.4f}, {d1['ci95'][1]:+.4f}])",
        f"- combined_healthy - self_healthy: {d2['mean']:+.4f} "
        f"(95% CI [{d2['ci95'][0]:+.4f}, {d2['ci95'][1]:+.4f}])",
        f"- Superadditivity interaction: {inter['mean']:+.4f} "
        f"(95% CI [{inter['ci95'][0]:+.4f}, {inter['ci95'][1]:+.4f}], "
        f"paired sd {inter['sd']:.3f})",
        f"- combined_own - flipped_only: {d_own['mean']:+.4f} "
        f"(95% CI [{d_own['ci95'][0]:+.4f}, {d_own['ci95'][1]:+.4f}])",
        f"- combined_healthy - no_shock benchmark: {d_ns['mean']:+.4f} "
        f"(95% CI [{d_ns['ci95'][0]:+.4f}, {d_ns['ci95'][1]:+.4f}])",
        "",
        "## CI trajectory (g10/50/100/200)",
        "",
    ]
    for name in sk.ARMS:
        a = arms[name]
        lines.append(
            f"- {name}: {a['g10']['ci']:.3f}/{a['g50']['ci']:.3f}/"
            f"{a['g100']['ci']:.3f}/{a['g200']['ci']:.3f}")
    lines += [
        "",
        "## Honest limits",
        "",
        "Classical toy only. \"Trauma\", \"self-knowing\",",
        "\"crystallize\", \"DNA\" are metaphors for pattern-copying",
        "dynamics. NO claims about real trauma, genetics,",
        "consciousness, or psychology. One lattice, one shock",
        "geometry, one flip rate; the healthy reference is the",
        "exact founder pattern (information-carrying control,",
        "not a demonstrated physical mechanism).",
        "",
    ]
    with open(path, "w") as fh:
        fh.write("\n".join(lines))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=303)
    parser.add_argument("--out-prefix", default="results_v0.2.0")
    args = parser.parse_args()
    results = evaluate(args.seed)
    with open(f"{args.out_prefix}.json", "w") as fh:
        json.dump(results, fh, indent=2, sort_keys=True)
        fh.write("\n")
    write_md(results, f"{args.out_prefix}.md")
    print(results["score"], results["claims"])


if __name__ == "__main__":
    main()
