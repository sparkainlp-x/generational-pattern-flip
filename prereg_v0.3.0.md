<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.3.0 — Crystallization rhythm (flick / tic-tac / time)

Date: 2026-12-13. Frozen BEFORE measuring. Scored seed 505
(FRESH); robustness seed 606, kept out of the package.
Pilot: seed 299, pop 128, grid-ranging only; pilot values
quoted below, bars set inside pilot margins. v0.1.0/v0.2.0
files intact; mechanics reused from genflip.py/selfknow.py
via flick.py. Local only, not pushed.

## Jean's fragment (verbatim)

"Crystallization flick tic tac tine interaction"

## Interpretation (metaphors only)

Does RHYTHM change crystallization? Flick = brief impulses
of self-knowing pinning; tic-tac = alternating reference
(healthy / own snapshot); time interaction = period
dependence, possible resonance with the copying/relaxation
timescale. Baseline: v0.2.0 combined arm (targeted flips
mu = 0.02 + steady pinning toward the healthy/founder
reference at a_self = 0.15, CI 0.593 at g100). All arms keep
targeted flips. T = dwell (half-period) in generations:
flick on T / off T; tic-tac healthy T / own T. Primary
readout CI = fidelity_to_founder - weak/48 - walls/144 at
g100 (g200 and phase-averaged CI over gens 85-100
secondary); stress viability, drift 51-100, weak count
reported alongside.

## Arms (paired lineages, common random numbers)

Pop 256/arm, 200 generations, 25 arms stacked vectorized.
Steady arm replicates selfknow combined_healthy at equal
seed/pop/gens (same RNG layout, algebraically identical
force math; exact CI agreement in tests).

1. steady — v0.2.0 combined baseline replication.
2. flipped_only — no pinning (control).
3. steady_mixed — pinning toward healthy AND own at 0.075
   each (matched dose, mixed content, no rhythm).
4-9. flick_dose_T{1,2,4,8,16,32} — healthy pinning 0.30
   on / 0 off, duty 50%: time-averaged dose = steady.
10-15. flick_peak_T{1,2,4,8,16,32} — 0.15 on / 0 off:
   peak-matched, half dose (separates dose from rhythm).
16-20. tictac_T{1,2,4,8,16} — alternate healthy/own
   reference at 0.15; time-averaged reference mixed.
21-23. impulse_P{4,8,16} — one generation at amplitude
   0.15*P every P generations (dose-matched; amplitude
   grows with P, so nonlinearity/saturation is a stated
   confound, tested as C6 not hidden).
24-25. shuffled_flick_T{2,8} — dose-matched flick toward a
   shuffled founder reference (rhythm without information).

Known finite-horizon imbalance, disclosed in advance: arms
start in the on/tic phase, so over gens 1-100 mean dose for
T >= 8 is 0.156 vs steady 0.150 (+4%) and endpoint phase at
g100 differs by T (T32 ends 4 generations into its off
phase). Phase-averaged CI 85-100 is reported to check that
headline contrasts are not endpoint-phase artifacts.

Pilot (seed 299, pop 128, g100): steady CI 0.593,
flipped_only 0.514, steady_mixed 0.553. flick_dose CI(T):
T1 0.600, T2 0.601, T4 0.604, T8 0.604, T16 0.600,
T32 0.623 (paired diffs vs steady +0.007..+0.011 for
T1-16, +0.030 at T32). flick_peak 0.551-0.566 (all below
steady). tictac 0.557-0.565, each above steady_mixed by
+0.004..+0.013 (mean +0.008). impulse P4 0.613, P8 0.692,
P16 0.774 (founder CI 0.778: near-total reset at amplitude
2.4). shuffled_flick 0.501/0.498, below flipped_only.
Power: paired-diff sd ~0.05-0.085 at pop 128; pop 256 gives
SE ~0.003-0.005 on paired CI differences, inside the bars
below. Estimated scored runtime ~8 min.

## Frozen claims (endpoint g100 unless stated)

Curve contrasts average per-lineage CI over the stated T set
before pairing (no best-T selection).

- C1 (BASELINE REPLICATION): steady CI in [0.56, 0.63] AND
  paired steady - flipped_only >= 0.05. (Pilot 0.593,
  +0.079.)
- C2 (H1 RHYTHM EFFECT, dose-matched flick): mean paired
  CI diff flick_dose T in {1,2,4,8,16} minus steady
  >= 0.004. Two-sided honest in design; pilot direction is
  positive (+0.009 mean), bar frozen in that direction.
- C3 (H2 RESONANCE): interior peak of the flick_dose curve:
  max mean CI over T in {2,4,8,16} exceeds BOTH endpoints
  (T1 and T32) by >= 0.005. Pilot curve does NOT show this
  (T32 highest, 0.623); bar retained unsoftened — a FAIL
  reads as no interior resonance at these periods, long
  dwell wins.
- C4 (LONG DWELL): paired flick_dose_T32 - flick_dose_T1
  >= 0.010. (Pilot +0.023.) Period dependence direction:
  longer on-blocks crystallize more at matched dose.
- C5 (H3 TIC-TAC vs STEADY MIXED): mean paired CI diff
  tictac T in {1,2,4,8,16} minus steady_mixed >= 0.004.
  Alternation itself, not mixed content, carries the gain.
  (Pilot +0.008.)
- C6 (H4 DOSE CONFOUND): mean paired flick_dose minus
  flick_peak over T in {1,2,4,8,16} >= 0.030 AND mean
  flick_peak minus steady <= -0.020. Half-dose rhythm does
  not compensate for lost dose. (Pilot +0.047, -0.036.)
- C7 (IMPULSE AMPLITUDE): paired impulse_P16 - steady
  >= 0.10 AND mean CI ordering impulse_P16 > impulse_P8 >
  impulse_P4 > steady. Stated confound: dose-matching by
  amplitude x time enters the nonlinear/saturation regime;
  this tests impulse strength, not pure rhythm.
  (Pilot +0.182, 0.774 > 0.692 > 0.613 > 0.593.)
- C8 (H5 SHUFFLED NULL): mean paired shuffled_flick
  T in {2,8} minus flipped_only <= 0.005. Rhythm without
  reference information does not crystallize.
  (Pilot -0.015.)

Secondary readouts (no bars): full CI(T) curves at g100,
g200, and phase-averaged 85-100; stress viability and
drift by arm; tictac best-T; impulse weak counts.

## Falsification criteria (stated in advance)

- If C2 fails (dose-matched flick <= steady + 0.004),
  rhythm at matched dose does not help crystallization at
  T1-16 in this toy; steady self-knowing stands.
- If C3 fails while C4 passes, there is no interior
  resonance peak; period dependence is long-dwell monotone
  over the swept range, and "resonance" language dies.
- If C5 fails, tic-tac alternation adds nothing over a
  steady mixed reference; reference content, not rhythm,
  explains tic-tac outcomes.
- If C6 fails because flick_peak matches flick_dose,
  rhythm compensates for dose and the dose reading dies.
- If C8 fails (shuffled flick gains over flipped_only),
  pinning rhythm per se, not reference information, does
  work and the self-knowing interpretation weakens.

## Honest limits

Classical toy only. "Trauma", "self-knowing", "crystallize",
"flick", "tic-tac" are metaphors for pattern-copying
dynamics. NO claims about real trauma, genetics,
consciousness, or psychology. One lattice, one shock
geometry, one flip rate, one duty cycle (50%); healthy
reference is the exact founder pattern (information-carrying
control, not a demonstrated physical mechanism). Impulse
arms confound period with amplitude by construction.
