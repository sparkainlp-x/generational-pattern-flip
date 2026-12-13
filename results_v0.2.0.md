<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.2.0 — Self-knowing x flipping

Seed 303. Score: **7/8 claims PASS** (C1 PASS, C2 PASS, C3 FAIL, C4 PASS, C5 PASS, C6 PASS, C7 PASS, C8 PASS).
Preregistration: `prereg_v0.2.0.md` (frozen BEFORE measuring).

Primary crystallization index CI = fidelity_to_founder - weak/48 - walls/144, endpoint generation 100, pop 512 paired lineages, a_self 0.15 (hi arms 0.30).

## Arm table (g100)

| arm | CI | fidelity | weak | walls | flipped frac | patch retention | drift 51-100 | stress viability |
|---|---|---|---|---|---|---|---|---|
| trauma_only | 0.439 | 0.813 | 2.34 | 46.9 | 0.312 | 0.735 | 0.0014 | 0.462 |
| flipped_only | 0.508 | 0.823 | 1.12 | 42.0 | 0.672 | 0.669 | 0.0015 | 0.485 |
| self_own | 0.427 | 0.832 | 3.04 | 49.2 | 0.160 | 0.811 | 0.0009 | 0.456 |
| self_healthy | 0.541 | 0.879 | 1.62 | 43.9 | 0.494 | 0.707 | 0.0011 | 0.491 |
| combined_healthy | 0.593 | 0.886 | 0.64 | 40.2 | 0.807 | 0.650 | 0.0012 | 0.512 |
| combined_own | 0.515 | 0.845 | 1.40 | 43.4 | 0.598 | 0.724 | 0.0011 | 0.488 |
| no_shock | 0.678 | 0.945 | 0.34 | 37.4 | 0.930 | 0.495 | 0.0008 | 0.521 |
| shuffled_ref | 0.393 | 0.794 | 2.95 | 49.0 | 0.180 | 0.754 | 0.0015 | 0.447 |
| self_own_hi | 0.412 | 0.844 | 3.78 | 51.0 | 0.074 | 0.874 | 0.0006 | 0.442 |
| self_healthy_hi | 0.638 | 0.930 | 0.80 | 39.5 | 0.760 | 0.648 | 0.0010 | 0.511 |
| combined_healthy_hi | 0.666 | 0.930 | 0.25 | 37.3 | 0.947 | 0.611 | 0.0010 | 0.525 |

## Paired contrasts (CI, g100)

- combined_healthy - flipped_only: +0.0849 (95% CI [+0.0786, +0.0913])
- combined_healthy - self_healthy: +0.0520 (95% CI [+0.0465, +0.0575])
- Superadditivity interaction: -0.0173 (95% CI [-0.0224, -0.0121], paired sd 0.060)
- combined_own - flipped_only: +0.0067 (95% CI [+0.0002, +0.0132])
- combined_healthy - no_shock benchmark: -0.0848 (95% CI [-0.0922, -0.0773])

## CI trajectory (g10/50/100/200)

- trauma_only: 0.362/0.414/0.439/0.446
- flipped_only: 0.375/0.464/0.508/0.510
- self_own: 0.353/0.396/0.427/0.452
- self_healthy: 0.378/0.476/0.541/0.591
- combined_healthy: 0.391/0.523/0.593/0.619
- combined_own: 0.366/0.454/0.515/0.541
- no_shock: 0.767/0.725/0.678/0.610
- shuffled_ref: 0.353/0.382/0.393/0.377
- self_own_hi: 0.349/0.380/0.412/0.447
- self_healthy_hi: 0.400/0.553/0.638/0.699
- combined_healthy_hi: 0.413/0.590/0.666/0.701

## Honest limits

Classical toy only. "Trauma", "self-knowing",
"crystallize", "DNA" are metaphors for pattern-copying
dynamics. NO claims about real trauma, genetics,
consciousness, or psychology. One lattice, one shock
geometry, one flip rate; the healthy reference is the
exact founder pattern (information-carrying control,
not a demonstrated physical mechanism).
