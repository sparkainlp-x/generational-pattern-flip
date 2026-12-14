<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.4.0 — Hunt for resonance / explain the jump

Seed 707. Score: **5/8 claims PASS** (D1 PASS, D2 FAIL, D3 FAIL, D4 PASS, D5 PASS, D6 FAIL, D7 PASS, D8 PASS).
Preregistration: `prereg_v0.4.0.md` (frozen BEFORE measuring).

## Answer to Jean's question

How to make 8/8? In v0.3.0, 8/8 would have required an
interior dwell peak beating both T1 and T32 by >= 0.005.
Bars were not moved and v0.3.0 was not re-scored. v0.4.0
explored every legitimate resonance mechanism: duty cycle
at long dwell, amplitude x period surface, finer dwells
at cycle-complete horizons, intrinsic-timescale matching
(kappa, sigma), lived-reference refresh rhythm, rhythm x
noise, and a 4x-population resolution of C2. D2/D3 PASS
only if resonance is actually found.

- Resonance on the surface (D2): absent everywhere explored.
- Timescale-matched moving peak (D3): absent.
- T32 jump mechanism (D1): finer T32 diff vs steady +0.0122 at g100 vs -0.0106 at cycle-complete H192; duty25-duty75 +0.0258. Finite-horizon dose/phase imbalance plus amplitude concentration, not dwell resonance.
- C2 resolved (D4): flick T1-16 mean - steady +0.0054, 95% CI [+0.0022, +0.0087] at pop 1024.
- Best legitimate dose-matched configuration (D8): duty:on32_duty25_amp060, gain +0.0153 over same-block steady (best-of-set, selection bias disclosed).

## Block duty (pop 96, gens 128)

| arm | CI g100 | CI g128 | weak | flipped frac |
|---|---|---|---|---|
| block32_then_off | 0.568 | 0.565 | 0.73 | 0.760 |
| duty25_L16_amp060 | 0.639 | 0.628 | 0.35 | 0.865 |
| duty50_L32_amp030 | 0.620 | 0.615 | 0.42 | 0.885 |
| duty75_L48_amp020 | 0.608 | 0.603 | 0.59 | 0.823 |
| flipped_only | 0.506 | 0.510 | 0.98 | 0.708 |
| on32_duty25_amp060 | 0.640 | 0.629 | 0.36 | 0.906 |
| shuffled_duty50 | 0.463 | 0.479 | 1.25 | 0.656 |
| steady015 | 0.604 | 0.614 | 0.53 | 0.844 |
| steady030 | 0.664 | 0.687 | 0.12 | 0.969 |
| steady060 | 0.750 | 0.758 | 0.01 | 1.000 |

## Block surface (pop 80, gens 128)

| arm | CI g100 | CI g128 | weak | flipped frac |
|---|---|---|---|---|
| flick_amp0.15_T1 | 0.571 | 0.583 | 0.36 | 0.938 |
| flick_amp0.15_T16 | 0.563 | 0.576 | 0.62 | 0.800 |
| flick_amp0.15_T2 | 0.563 | 0.580 | 0.50 | 0.900 |
| flick_amp0.15_T32 | 0.581 | 0.583 | 0.51 | 0.863 |
| flick_amp0.15_T4 | 0.569 | 0.581 | 0.47 | 0.875 |
| flick_amp0.15_T8 | 0.566 | 0.577 | 0.51 | 0.887 |
| flick_amp0.30_T1 | 0.613 | 0.623 | 0.24 | 0.963 |
| flick_amp0.30_T16 | 0.598 | 0.610 | 0.39 | 0.900 |
| flick_amp0.30_T2 | 0.597 | 0.615 | 0.38 | 0.912 |
| flick_amp0.30_T32 | 0.630 | 0.626 | 0.30 | 0.912 |
| flick_amp0.30_T4 | 0.607 | 0.618 | 0.36 | 0.900 |
| flick_amp0.30_T8 | 0.611 | 0.620 | 0.31 | 0.938 |
| flick_amp0.45_T1 | 0.650 | 0.663 | 0.14 | 0.988 |
| flick_amp0.45_T16 | 0.641 | 0.653 | 0.21 | 0.963 |
| flick_amp0.45_T2 | 0.639 | 0.659 | 0.15 | 0.975 |
| flick_amp0.45_T32 | 0.679 | 0.669 | 0.10 | 0.988 |
| flick_amp0.45_T4 | 0.642 | 0.653 | 0.19 | 0.950 |
| flick_amp0.45_T8 | 0.650 | 0.662 | 0.19 | 0.950 |
| flick_amp0.60_T1 | 0.690 | 0.704 | 0.09 | 0.988 |
| flick_amp0.60_T16 | 0.677 | 0.689 | 0.12 | 0.988 |
| flick_amp0.60_T2 | 0.675 | 0.692 | 0.10 | 0.963 |
| flick_amp0.60_T32 | 0.713 | 0.694 | 0.14 | 0.975 |
| flick_amp0.60_T4 | 0.676 | 0.690 | 0.15 | 0.975 |
| flick_amp0.60_T8 | 0.683 | 0.692 | 0.15 | 0.975 |
| steady_dose0.075 | 0.565 | 0.581 | 0.46 | 0.875 |
| steady_dose0.150 | 0.611 | 0.625 | 0.30 | 0.963 |
| steady_dose0.225 | 0.641 | 0.656 | 0.24 | 0.925 |
| steady_dose0.300 | 0.673 | 0.685 | 0.15 | 0.963 |

## Block finer (pop 96, gens 256)

| arm | CI g100 | CI g128 | CI g192 | CI g200 | CI g224 | CI g240 | CI g256 | weak | flipped frac |
|---|---|---|---|---|---|---|---|---|---|
| flick_T20 | 0.609 | 0.614 | 0.619 | 0.613 | 0.624 | 0.616 | 0.627 | 0.14 | 0.990 |
| flick_T24 | 0.602 | 0.622 | 0.606 | 0.617 | 0.622 | 0.617 | 0.627 | 0.21 | 0.958 |
| flick_T28 | 0.603 | 0.620 | 0.626 | 0.622 | 0.604 | 0.620 | 0.627 | 0.20 | 0.948 |
| flick_T32 | 0.613 | 0.602 | 0.607 | 0.615 | 0.632 | 0.623 | 0.616 | 0.25 | 0.958 |
| flick_T40 | 0.603 | 0.618 | 0.622 | 0.626 | 0.606 | 0.601 | 0.612 | 0.14 | 0.979 |
| flick_T48 | 0.601 | 0.627 | 0.598 | 0.606 | 0.627 | 0.637 | 0.624 | 0.22 | 0.969 |
| flick_T64 | 0.620 | 0.616 | 0.658 | 0.650 | 0.630 | 0.621 | 0.617 | 0.21 | 0.969 |
| steady015 | 0.601 | 0.610 | 0.618 | 0.618 | 0.614 | 0.615 | 0.615 | 0.20 | 0.969 |

## Block timescale (pop 80, gens 128)

| arm | CI g100 | CI g128 | weak | flipped frac |
|---|---|---|---|---|
| base_flick_T1 | 0.613 | 0.623 | 0.24 | 0.963 |
| base_flick_T16 | 0.598 | 0.610 | 0.39 | 0.900 |
| base_flick_T32 | 0.630 | 0.626 | 0.30 | 0.912 |
| base_flick_T4 | 0.607 | 0.618 | 0.36 | 0.900 |
| base_steady | 0.611 | 0.625 | 0.30 | 0.963 |
| k_hi_flick_T1 | 0.675 | 0.681 | 0.04 | 0.988 |
| k_hi_flick_T16 | 0.681 | 0.688 | 0.01 | 1.000 |
| k_hi_flick_T32 | 0.697 | 0.693 | 0.03 | 1.000 |
| k_hi_flick_T4 | 0.678 | 0.684 | 0.03 | 1.000 |
| k_hi_steady | 0.680 | 0.684 | 0.03 | 0.988 |
| k_lo_flick_T1 | 0.536 | 0.556 | 0.93 | 0.762 |
| k_lo_flick_T16 | 0.532 | 0.552 | 1.07 | 0.700 |
| k_lo_flick_T32 | 0.567 | 0.556 | 0.93 | 0.738 |
| k_lo_flick_T4 | 0.523 | 0.544 | 1.15 | 0.662 |
| k_lo_steady | 0.531 | 0.544 | 1.19 | 0.675 |
| s_hi_flick_T1 | 0.343 | 0.330 | 2.20 | 0.338 |
| s_hi_flick_T16 | 0.306 | 0.248 | 2.83 | 0.212 |
| s_hi_flick_T32 | 0.381 | 0.197 | 3.23 | 0.200 |
| s_hi_flick_T4 | 0.351 | 0.330 | 2.31 | 0.338 |
| s_hi_steady | 0.327 | 0.331 | 2.39 | 0.362 |
| s_lo_flick_T1 | 0.515 | 0.544 | 1.69 | 0.500 |
| s_lo_flick_T16 | 0.510 | 0.540 | 1.79 | 0.475 |
| s_lo_flick_T32 | 0.515 | 0.545 | 1.69 | 0.500 |
| s_lo_flick_T4 | 0.513 | 0.545 | 1.70 | 0.500 |
| s_lo_steady | 0.507 | 0.538 | 1.80 | 0.487 |

## Block lived (pop 160, gens 128)

| arm | CI g100 | CI g128 | weak | flipped frac |
|---|---|---|---|---|
| fixed_founder | 0.595 | 0.611 | 0.44 | 0.894 |
| flipped_only | 0.504 | 0.511 | 0.97 | 0.694 |
| lived_T1 | 0.557 | 0.559 | 0.53 | 0.869 |
| lived_T16 | 0.551 | 0.554 | 0.62 | 0.838 |
| lived_T4 | 0.555 | 0.557 | 0.51 | 0.875 |
| lived_T64 | 0.541 | 0.562 | 0.70 | 0.825 |
| lived_never | 0.514 | 0.532 | 1.08 | 0.700 |
| steady_shuffled | 0.479 | 0.484 | 1.31 | 0.569 |

## Block c2 (pop 1024, gens 100)

| arm | CI g100 | weak | flipped frac |
|---|---|---|---|
| flick_dose_T1 | 0.596 | 0.62 | 0.830 |
| flick_dose_T16 | 0.599 | 0.62 | 0.826 |
| flick_dose_T2 | 0.592 | 0.66 | 0.821 |
| flick_dose_T4 | 0.596 | 0.62 | 0.844 |
| flick_dose_T8 | 0.598 | 0.65 | 0.826 |
| steady015 | 0.591 | 0.71 | 0.799 |

## Surface interior-ridge margins (g128)

- amp0.15: TT1 0.583 TT16 0.576 TT2 0.580 TT32 0.583 TT4 0.581 TT8 0.577 (steady dose 0.581; interior T4 margins -0.003/-0.002)
- amp0.30: TT1 0.623 TT16 0.610 TT2 0.615 TT32 0.626 TT4 0.618 TT8 0.620 (steady dose 0.625; interior T8 margins -0.002/-0.006)
- amp0.45: TT1 0.663 TT16 0.653 TT2 0.659 TT32 0.669 TT4 0.653 TT8 0.662 (steady dose 0.656; interior T8 margins -0.001/-0.007)
- amp0.60: TT1 0.704 TT16 0.689 TT2 0.692 TT32 0.694 TT4 0.690 TT8 0.692 (steady dose 0.685; interior T8 margins -0.012/-0.002)

## Finer dwells: g100 vs cycle horizon

- T20: g100 diff +0.0080, H200 diff -0.0058 (SE 0.0066), phase-avg diff -0.0012
- T24: g100 diff +0.0007, H192 diff -0.0114 (SE 0.0066), phase-avg diff -0.0091
- T28: g100 diff +0.0022, H224 diff -0.0101 (SE 0.0066), phase-avg diff -0.0038
- T32: g100 diff +0.0122, H192 diff -0.0106 (SE 0.0073), phase-avg diff -0.0077
- T40: g100 diff +0.0016, H240 diff -0.0137 (SE 0.0082), phase-avg diff -0.0114
- T48: g100 diff -0.0005, H192 diff -0.0195 (SE 0.0074), phase-avg diff -0.0196
- T64: g100 diff +0.0186, H256 diff +0.0022 (SE 0.0069), phase-avg diff +0.0047

## Timescale curves (g128)

- base: steady 0.625, TT1 0.623 TT16 0.610 TT32 0.626 TT4 0.618; flick T1-16 mean - steady -0.0087 (SE 0.0054)
- k_hi: steady 0.684, TT1 0.681 TT16 0.688 TT32 0.693 TT4 0.684; flick T1-16 mean - steady +0.0002 (SE 0.0043)
- k_lo: steady 0.544, TT1 0.556 TT16 0.552 TT32 0.556 TT4 0.544; flick T1-16 mean - steady +0.0069 (SE 0.0071)
- s_hi: steady 0.331, TT1 0.330 TT16 0.248 TT32 0.197 TT4 0.330; flick T1-16 mean - steady -0.0280 (SE 0.0142)
- s_lo: steady 0.538, TT1 0.544 TT16 0.540 TT32 0.545 TT4 0.545; flick T1-16 mean - steady +0.0050 (SE 0.0018)

## Paired contrasts (headline)

- c2_flick_T16_minus_steady: +0.0086 (95% CI [+0.0045, +0.0128])
- c2_flick_T1_minus_steady: +0.0049 (95% CI [+0.0006, +0.0091])
- c2_flick_T2_minus_steady: +0.0013 (95% CI [-0.0029, +0.0055])
- c2_flick_T4_minus_steady: +0.0050 (95% CI [+0.0009, +0.0092])
- c2_flick_T8_minus_steady: +0.0073 (95% CI [+0.0033, +0.0112])
- c2_flick_mean_minus_steady: +0.0054 (95% CI [+0.0022, +0.0087])
- duty_block32_then_off_minus_flipped_only: +0.0548 (95% CI [+0.0419, +0.0677])
- duty_duty25_L16_amp060_minus_duty50_L32_amp030: +0.0131 (95% CI [-0.0017, +0.0278])
- duty_duty25_L16_amp060_minus_duty75_L48_amp020: +0.0258 (95% CI [+0.0111, +0.0404])
- duty_duty50_L32_amp030_minus_duty75_L48_amp020: +0.0127 (95% CI [+0.0009, +0.0244])
- duty_duty50_L32_amp030_minus_steady015: +0.0015 (95% CI [-0.0134, +0.0165])
- duty_on32_duty25_amp060_minus_duty25_L16_amp060: +0.0007 (95% CI [-0.0138, +0.0153])
- duty_on32_duty25_amp060_minus_steady015: +0.0153 (95% CI [-0.0009, +0.0315])
- duty_shuffled_duty50_minus_flipped_only: -0.0312 (95% CI [-0.0481, -0.0143])
- duty_steady030_minus_duty50_L32_amp030: +0.0715 (95% CI [+0.0584, +0.0845])
- finer_T20_g100_minus_steady: +0.0080 (95% CI [-0.0058, +0.0218])
- finer_T20_horizon_minus_steady: -0.0058 (95% CI [-0.0188, +0.0072])
- finer_T24_g100_minus_steady: +0.0007 (95% CI [-0.0135, +0.0148])
- finer_T24_horizon_minus_steady: -0.0114 (95% CI [-0.0244, +0.0016])
- finer_T28_g100_minus_steady: +0.0022 (95% CI [-0.0095, +0.0140])
- finer_T28_horizon_minus_steady: -0.0101 (95% CI [-0.0230, +0.0029])
- finer_T32_g100_minus_steady: +0.0122 (95% CI [+0.0000, +0.0244])
- finer_T32_horizon_minus_steady: -0.0106 (95% CI [-0.0249, +0.0036])
- finer_T40_g100_minus_steady: +0.0016 (95% CI [-0.0141, +0.0173])
- finer_T40_horizon_minus_steady: -0.0137 (95% CI [-0.0299, +0.0024])
- finer_T48_g100_minus_steady: -0.0005 (95% CI [-0.0139, +0.0129])
- finer_T48_horizon_minus_steady: -0.0195 (95% CI [-0.0340, -0.0051])
- finer_T64_g100_minus_steady: +0.0186 (95% CI [+0.0042, +0.0330])
- finer_T64_horizon_minus_steady: +0.0022 (95% CI [-0.0113, +0.0157])
- lived_T64_minus_mean_T1_4_16: +0.0049 (95% CI [-0.0025, +0.0123])
- lived_mean_T1_4_16_minus_fixed: -0.0546 (95% CI [-0.0625, -0.0467])
- lived_mean_T1_4_16_minus_never: +0.0246 (95% CI [+0.0153, +0.0340])
- lived_steady_shuffled_minus_flipped: -0.0271 (95% CI [-0.0398, -0.0145])
- timescale_base_flick_mean_minus_steady: -0.0087 (95% CI [-0.0192, +0.0018])
- timescale_k_hi_flick_mean_minus_steady: +0.0002 (95% CI [-0.0082, +0.0086])
- timescale_k_lo_flick_mean_minus_steady: +0.0069 (95% CI [-0.0069, +0.0208])
- timescale_s_hi_flick_mean_minus_steady: -0.0280 (95% CI [-0.0559, -0.0001])
- timescale_s_lo_flick_mean_minus_steady: +0.0050 (95% CI [+0.0014, +0.0086])

## Honest limits

Classical toy only. "Trauma", "self-knowing",
"crystallize", "flick", "resonance", "lived
reference" are metaphors for pattern-copying dynamics.
NO claims about real trauma, genetics, consciousness,
or psychology. One lattice, one shock geometry, one
flip rate. The healthy reference is the exact founder
pattern (information-carrying control); the lived
reference is population-best by weak/walls (no founder
information) but selection is a designed mechanism.
Amplitude rows above 0.30 carry higher dose; only
within-row period contrasts are dose-matched. D8 is
best-of-set with selection bias by construction.
