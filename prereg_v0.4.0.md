<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.4.0 — Hunt for resonance / explain the jump

Date: 2026-12-13. Frozen BEFORE scored measuring. Scored
seed 707 (FRESH); robustness seed 808, kept out of the
package. Pilot: seed 199, reduced pops (duty 64, surface 48,
finer 64, timescale 48, lived 64, c2 192), grid-ranging only;
pilot values quoted below, bars set inside pilot margins
except D2/D3, whose bars are the resonance criteria
themselves. Earlier files intact; mechanics in resonance.py.
Local only, not pushed.

## Jean's ask (verbatim)

"How to make 8/8 test ok. Explore all possible for Do all
logic for maximum scientific outcomes"

## Honest frame

v0.3.0 scored 7/8. The failed claim was C3 resonance: no
interior peak, flick CI flat at dwell T1-16, jump at T32
long dwell. Robustness C2 also failed: the small T1-16 flick
gain (+0.009 scored) did not replicate (+0.000). We do NOT
move v0.3.0 bars and do NOT re-score v0.3.0. An 8/8 in
v0.3.0 would have required an interior dwell peak beating
both T1 and T32 by >= 0.005 — the data said otherwise, and
that FAIL is the result. v0.4.0 explores every mechanism
that could LEGITIMATELY produce a resonance, or explain the
long-dwell jump, under new frozen claims D1-D8. A clean
negative (no resonance anywhere in the explored space,
mechanism identified) is a maximum-scientific-outcome
result, not a failed exploration. D2/D3 below PASS only if
resonance is actually found; they are expected to FAIL on
pilot evidence, and that expectation is stated in advance.

## Design (staged, six blocks)

Paired lineages, common random numbers within each block;
same seed across blocks. All arms keep targeted weak-site
flips mu = 0.02. CI = fidelity_to_founder - weak/48 -
walls/144. Horizons are cycle-complete (exact total dose)
unless stated: duty periods 64/128 -> g128 primary;
surface/timescale/lived periods divide 128 -> g128 primary;
finer dwells read at per-dwell cycle-complete horizons
H_T = smallest multiple of 2T >= 192 (T20:200, T24:192,
T28:224, T32:192, T40:240, T48:192, T64:256) against steady
at the same horizon, plus g100 and phase-averaged CI over
the last 16 generations before each horizon; c2 primary
endpoint is the original v0.3.0 g100. Scored pops: duty 96,
surface 80, finer 96, timescale 80, lived 160, c2 1024
(4x v0.3.0). Total ~1.64M row-generations; pilot (0.72M)
took 1192 s wall under heavy CPU contention (~5 CPU-min);
scored run estimated ~10 CPU-min, wall time contention-
dependent. Blocks run in parallel (2 workers); assembly
order fixed, deterministic.

1. DUTY (10 arms, g128): flipped_only, steady015/030/060,
   period-64 duty cycle at matched dose (mean 0.15):
   duty25_L16_amp060, duty50_L32_amp030 (= v0.3.0 flick
   T32), duty75_L48_amp020; on32_duty25_amp060 (same
   amplitude/duty as duty25, double on+off block);
   block32_then_off (one 32-gen season at 0.30, then off);
   shuffled_duty50 (null). Separates on-block length vs
   off-block recovery vs sustained amplitude.
2. SURFACE (28 arms, g128): on-block amplitude
   {0.15, 0.30, 0.45, 0.60} x dwell {1,2,4,8,16,32} at
   duty 50% (dose = amp/2 constant within a row), plus
   steady at each dose {0.075, 0.15, 0.225, 0.30}.
   Resonance would be an interior ridge in a row.
3. FINER (8 arms): steady015 + dwell {20,24,28,32,40,48,64}
   amp 0.30 duty 50%. Is T32 a threshold, plateau, or
   finite-horizon artifact? g100 has dose/phase imbalance
   at large dwell (arms start in on phase); cycle-complete
   horizons remove it.
4. TIMESCALE (25 arms, g128): intrinsic timescale settings
   base (kappa 0.10, sigma 0.50), k_lo (0.05, 0.50),
   k_hi (0.20, 0.50), s_lo (0.10, 0.35), s_hi (0.10, 0.70);
   each steady015 + flick dwell {1,4,16,32} amp 0.30.
   True resonance test: a peak that MOVES with intrinsic
   timescale. Sigma settings double as rhythm x noise.
5. LIVED (8 arms, g128): flipped_only, fixed_founder
   steady015, steady_shuffled, lived_never, lived refresh
   T in {1,4,16,64}. Lived reference = population-best
   specimen (fewest weak, then fewest walls; selected
   WITHOUT founder information), refreshed at generations
   1+T, 1+2T, ...; initial reference is the g0 best (the
   trauma pattern). Reference provenance rhythm.
6. C2 (6 arms, g100, pop 1024): steady015 + dose-matched
   flick dwell {1,2,4,8,16}. Powered to resolve the
   v0.3.0 C2 contrast: pilot paired sd 0.055 gives
   SE ~0.0017 at pop 1024.

Pilot (seed 199) headline values: duty g128 duty25 0.624,
duty50 0.617, duty75 0.613, on32_duty25 0.629,
steady015 0.612, steady030 0.690, block32_then_off 0.579,
shuffled 0.488 vs flipped 0.507. Surface rows flat;
interior margins (max T2-16 minus T1/T32): amp0.15
+0.009/+0.006, amp0.30 +0.004/+0.008, amp0.45 +0.005/+0.010,
amp0.60 -0.003/+0.001. Finer T32: g100 diff vs steady
+0.038, cycle-horizon (H192) diff +0.001, phase-averaged
+0.004; all finer horizon diffs +0.001..+0.009.
Timescale flick T1-16 mean minus steady: base +0.010,
k_lo +0.016, k_hi -0.001, s_lo +0.000, s_hi -0.022
(s_hi T32 CI 0.213 vs steady 0.326: long off-blocks at
high noise destroy the pattern). Lived g128: T1/T4/T16
0.579, T64 0.543, never 0.532, fixed founder 0.612.
C2 pilot pop 192: flick mean - steady +0.0063, SE 0.0039.

## Frozen claims D1-D8

- D1 (MECHANISM OF THE T32 JUMP): the jump is finite-
  horizon dose/phase imbalance plus amplitude
  concentration, not dwell resonance. PASS iff (a) finer
  T32 paired diff vs steady at g100 minus the same diff
  at cycle-complete H192 >= 0.015 (pilot +0.037) AND
  (b) duty25_L16_amp060 - duty75_L48_amp020 at g128
  >= 0.005 (pilot +0.011): at matched dose, concentrating
  pinning into higher-amplitude blocks wins.
- D2 (RESONANCE ON THE SURFACE): PASS iff some amplitude
  row has an interior dwell (T in {2,4,8,16}) whose mean
  CI exceeds BOTH endpoints (T1 and T32) by >= 0.010 at
  g128. Pilot best interior margin over the nearer
  endpoint is +0.006; expected FAIL = no resonance ridge
  anywhere on the amplitude x period surface.
- D3 (TIMESCALE-MATCHED RESONANCE): PASS iff at least two
  timescale settings have an interior peak (dwell in
  {4,16} exceeding both T1 and T32 mean CI by >= 0.010)
  at DIFFERENT dwells — a peak that moves with intrinsic
  timescale. Pilot: no setting has such a peak; expected
  FAIL = curve shape is dose/dwell mechanics, not
  timescale matching.
- D4 (C2 RESOLVED): pop-1024 flick T1-16 mean minus
  steady at g100: PASS iff the paired 95% CI excludes 0
  OR lies entirely within [-0.004, +0.004] (equivalence).
  Either direction resolves v0.3.0 C2. (Pilot +0.0063.)
- D5 (DUTY ORDERING): mean CI duty25 >= duty50 >= duty75
  at g128 AND duty25 - duty75 >= 0.005. (Pilot
  0.624 >= 0.617 >= 0.613, gap +0.011.)
- D6 (LIVED REFERENCE): mean lived T{1,4,16} minus
  lived_never >= 0.020 at g128 (pilot +0.047) AND
  lived_T64 <= mean lived T{1,4,16} - 0.010 (pilot
  -0.036: refresh too rare fails) AND mean lived
  T{1,4,16} <= fixed_founder - 0.010 (pilot -0.033:
  imperfect lived reference has a ceiling below the exact
  founder).
- D7 (NULLS STILL NULL): shuffled_duty50 - flipped_only
  (duty block, g128) <= 0.005 (pilot -0.019) AND
  steady_shuffled - flipped_only (lived block, g128)
  <= 0.005 (pilot -0.011). Rhythm/steady pinning without
  reference information does not crystallize.
- D8 (BEST LEGITIMATE CONFIGURATION): over the predefined
  dose-matched candidate set (duty duty25/duty50/duty75/
  on32_duty25; surface amp0.30 flick row; finer flick at
  cycle horizons; lived T{1,4,16,64}; timescale base
  flick), the best paired gain over the same-block steady
  control at the primary endpoint >= 0.012. (Pilot best
  +0.017: on32_duty25 and surface amp0.30_T8. Best-of-set
  selection bias disclosed; this is a configuration
  report, not a significance claim. Higher-dose arms
  steady030/060 and amp > 0.30 rows are excluded.)

Secondary readouts (no bars): full arm tables; surface
curves; finer g100 vs horizon vs phase-averaged diffs;
timescale curves incl. rhythm x noise (s_lo/s_hi flick
contrasts); lived reference fidelity/weak at last refresh;
block32_then_off retention; steady030/060 dose ceiling;
baseline steady CI per block vs v0.3.0 0.593 at g100.

## Falsification criteria (stated in advance)

- If D1 fails because the T32 horizon diff stays large
  (>= g100 diff - 0.015), the long-dwell jump is real
  dwell mechanics at exact dose and the artifact reading
  dies.
- If D2 or D3 passes, resonance exists in this toy and
  the v0.3.0 C3 FAIL was a range/resolution miss; the
  peak location then becomes the headline.
- If D5 reverses (duty75 > duty25), on-block length, not
  amplitude concentration, drives the duty effect.
- If D6 fails because lived matches fixed founder, an
  imperfect lived reference is as good as the exact
  founder and the provenance ceiling dies.
- If D7 fails, pinning without information crystallizes
  and the self-knowing interpretation weakens.
- If D4 fails (CI straddles 0 and exceeds the equivalence
  band), C2 remains unresolved even at pop 1024 and the
  effect, if any, is below ~0.004.

## Honest limits

Classical toy only. "Trauma", "self-knowing", "crystallize",
"flick", "resonance", "lived reference" are metaphors for
pattern-copying dynamics. NO claims about real trauma,
genetics, consciousness, or psychology. One lattice, one
shock geometry, one flip rate. The healthy reference is the
exact founder pattern (information-carrying control); the
lived reference is population-best by weak/walls (no founder
information) but selection is still a designed mechanism,
not a demonstrated physical one. Amplitude rows above 0.30
carry higher dose; only within-row period contrasts are
dose-matched. Best-of-set D8 has selection bias by
construction. Pops per block are modest except c2; paired
SEs are reported for every headline contrast.
