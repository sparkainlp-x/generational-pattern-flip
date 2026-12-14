<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.3.0 — Crystallization rhythm (flick / tic-tac / time)

Seed 505. Score: **7/8 claims PASS** (C1 PASS, C2 PASS, C3 FAIL, C4 PASS, C5 PASS, C6 PASS, C7 PASS, C8 PASS).
Preregistration: `prereg_v0.3.0.md` (frozen BEFORE measuring).

Primary crystallization index CI = fidelity_to_founder - weak/48 - walls/144, endpoint generation 100, pop 256 paired lineages, steady a_self 0.15 baseline (v0.2.0 combined). T = dwell (half-period) in generations.

## Arm table (g100)

| arm | CI | CI 85-100 | CI g200 | fidelity | weak | walls | flipped frac | drift 51-100 | stress viability |
|---|---|---|---|---|---|---|---|---|---|
| steady | 0.593 | 0.586 | 0.616 | 0.883 | 0.64 | 39.8 | 0.809 | 0.0012 | 0.499 |
| flipped_only | 0.514 | 0.508 | 0.509 | 0.825 | 1.08 | 41.6 | 0.691 | 0.0015 | 0.489 |
| steady_mixed | 0.553 | 0.545 | 0.575 | 0.862 | 0.98 | 41.5 | 0.719 | 0.0012 | 0.492 |
| flick_dose_T1 | 0.602 | 0.595 | 0.617 | 0.890 | 0.57 | 39.7 | 0.840 | 0.0013 | 0.488 |
| flick_dose_T2 | 0.598 | 0.592 | 0.619 | 0.887 | 0.59 | 39.8 | 0.824 | 0.0013 | 0.504 |
| flick_dose_T4 | 0.603 | 0.595 | 0.614 | 0.889 | 0.53 | 39.6 | 0.859 | 0.0013 | 0.503 |
| flick_dose_T8 | 0.606 | 0.598 | 0.628 | 0.892 | 0.52 | 39.5 | 0.859 | 0.0013 | 0.501 |
| flick_dose_T16 | 0.604 | 0.597 | 0.625 | 0.889 | 0.54 | 39.5 | 0.844 | 0.0013 | 0.490 |
| flick_dose_T32 | 0.622 | 0.616 | 0.625 | 0.901 | 0.45 | 38.9 | 0.879 | 0.0013 | 0.509 |
| flick_peak_T1 | 0.558 | 0.552 | 0.564 | 0.860 | 0.82 | 40.9 | 0.742 | 0.0014 | 0.482 |
| flick_peak_T2 | 0.557 | 0.551 | 0.568 | 0.859 | 0.88 | 40.9 | 0.750 | 0.0014 | 0.492 |
| flick_peak_T4 | 0.553 | 0.547 | 0.565 | 0.855 | 0.82 | 40.9 | 0.746 | 0.0014 | 0.495 |
| flick_peak_T8 | 0.562 | 0.555 | 0.574 | 0.862 | 0.80 | 40.7 | 0.777 | 0.0014 | 0.494 |
| flick_peak_T16 | 0.554 | 0.549 | 0.565 | 0.857 | 0.85 | 41.0 | 0.754 | 0.0014 | 0.494 |
| flick_peak_T32 | 0.568 | 0.562 | 0.567 | 0.864 | 0.75 | 40.4 | 0.793 | 0.0014 | 0.494 |
| tictac_T1 | 0.566 | 0.557 | 0.582 | 0.870 | 0.89 | 41.1 | 0.715 | 0.0012 | 0.489 |
| tictac_T2 | 0.562 | 0.554 | 0.582 | 0.867 | 0.90 | 41.2 | 0.742 | 0.0012 | 0.493 |
| tictac_T4 | 0.563 | 0.556 | 0.581 | 0.866 | 0.88 | 41.0 | 0.738 | 0.0012 | 0.496 |
| tictac_T8 | 0.561 | 0.554 | 0.582 | 0.867 | 0.95 | 41.1 | 0.707 | 0.0012 | 0.493 |
| tictac_T16 | 0.558 | 0.551 | 0.582 | 0.866 | 0.98 | 41.4 | 0.695 | 0.0011 | 0.491 |
| impulse_P4 | 0.617 | 0.611 | 0.630 | 0.894 | 0.36 | 38.8 | 0.922 | 0.0014 | 0.509 |
| impulse_P8 | 0.696 | 0.693 | 0.719 | 0.946 | 0.11 | 35.8 | 0.980 | 0.0016 | 0.532 |
| impulse_P16 | 0.773 | 0.770 | 0.770 | 0.998 | 0.01 | 32.3 | 1.000 | 0.0012 | 0.560 |
| shuffled_flick_T2 | 0.497 | 0.493 | 0.484 | 0.811 | 1.20 | 41.7 | 0.633 | 0.0017 | 0.494 |
| shuffled_flick_T8 | 0.491 | 0.489 | 0.472 | 0.808 | 1.22 | 42.0 | 0.613 | 0.0017 | 0.490 |

## CI(T) curves (g100 mean CI)

- flick_dose: T1 0.602 T2 0.598 T4 0.603 T8 0.606 T16 0.604 T32 0.622 (steady 0.593, steady_mixed 0.553)
- flick_peak: T1 0.558 T2 0.557 T4 0.553 T8 0.562 T16 0.554 T32 0.568 (steady 0.593, steady_mixed 0.553)
- tictac: T1 0.566 T2 0.562 T4 0.563 T8 0.561 T16 0.558 (steady 0.593, steady_mixed 0.553)

## Paired contrasts (CI, g100)

- steady - flipped_only (C1): +0.0792 (95% CI [+0.0702, +0.0882])
- flick_dose T1-16 mean - steady (C2 rhythm): +0.0094 (95% CI [+0.0025, +0.0163])
- flick_dose T32 - T1 (C4 long dwell): +0.0194 (95% CI [+0.0117, +0.0271])
- tictac mean - steady_mixed (C5 alternation): +0.0090 (95% CI [+0.0038, +0.0142])
- flick_dose - flick_peak T1-16 mean (C6 dose): +0.0456 (95% CI [+0.0403, +0.0510])
- flick_peak T1-16 mean - steady (C6): -0.0362 (95% CI [-0.0412, -0.0312])
- impulse_P16 - steady (C7): +0.1800 (95% CI [+0.1693, +0.1908])
- shuffled_flick mean - flipped_only (C8 null): -0.0204 (95% CI [-0.0296, -0.0111])

## Honest limits

Classical toy only. "Trauma", "self-knowing",
"crystallize", "flick", "tic-tac" are metaphors for
pattern-copying dynamics. NO claims about real trauma,
genetics, consciousness, or psychology. One lattice, one
shock geometry, one flip rate, one duty cycle (50%); the
healthy reference is the exact founder pattern
(information-carrying control, not a demonstrated
physical mechanism). Impulse arms confound period with
amplitude by construction. Finite-horizon dose/phase
imbalance at large T is disclosed in the preregistration;
phase-averaged CI 85-100 is in the arm table.
