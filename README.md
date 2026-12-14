<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# generational-pattern-flip

Classical Kuramoto toy: an ancestral shock stamps a clustered
set of weak sites into a founder pattern; descendants inherit
it through lineage copying over hundreds of generations. Can
specimens flip the inherited pattern, by which mechanism, and
do flipped specimens raise collective outcomes?

Jean's brief (2026-12-13): "explore possibilities of miles of
years in human history for creating various patterns ( ex
generations traumas) for output of a new specimens flipping
the traumas pattern and have higher synergy collective
evolution influence"

## Model

48-cell honeycomb torus (degree 6) of phase oscillators,
double-well pinning a = 1, coupling kappa = 0.10. A specimen
is a binary pattern; a weak site has <= 1 same-bit neighbour
(the DNA fecundity membrane weak-site law: weak-site count
causally governs copying survival). Copying: child =
decode(relax(parent*pi + N(0, 0.5))); viable = fidelity
>= 0.90. Founder = blocky stripe (weak 0). Trauma = checker-
board patch stamped into the founder (weak 6, clustered).
Scattered control = isolated flips matched to weak 6.
Flipped = weak count <= 1. Mechanisms: targeted weak-site
flips, random-site flips (control), recombination, majority-
coupled repair. Synergy: group stress with mean-field
coupling (flipped minority shielding?) and periodic-stress
selection on a flipped minority.

## v0.1.0 results (seed 101, 8/10; robustness seed 202, 10/10)

Ancestral cluster inherits: excess weak count +2.06 over
founder at generation 100, excess half-life 57.6 generations,
patch retention 0.74 at g100. Clustering vs matched scattered
weak sites: half-life ratio 0.94 scored (C2 FAIL) / 0.71
robustness — seed-sensitive, unresolved. Targeted weak-site
flips accelerate flipping (0.604 vs 0.312 flipped at g100);
random-site flips do not (0.250); recombination does not
(0.344); majority repair locks the ancestral pattern in
(0.073). Group stress gains are compositional — no minority
shielding (unflipped members 0.590 at 4/16 flipped vs 0.585
at 0/16). Periodic stress selects the flipped minority up
(0.25 -> 0.396 tag fraction at g100, decaying to 0.346 by
g200 as lineages converge). C7 shuffled sub-claim FAILs
scored (shuffled 0.420 vs trauma 0.413), passes robustness.

## v0.2.0 — Self-knowing x flipping (seed 303, 7/8; robustness seed 404, 6/8)

Jean's hypothesis (2026-12-13): "Output of self-knowing is
more crystallize after generation of traumas and higher self
Knowing DNA combined". Self-knowing = pinning toward a
reference pattern during copying (own snapshot vs healthy/
founder reference, a_self 0.15 primary, 0.30 sweep);
crystallization index CI = fidelity_to_founder - weak/48 -
walls/144 at generation 100, pop 512 paired lineages (common
random numbers). Combined (flips + healthy reference) is the
most crystallized arm: CI 0.593 vs flipped-only 0.508
(+0.085 paired) and self-knowing-only 0.541 (+0.052), stress
viability highest (0.512), drift below flipping alone.
Superadditivity FAILS (C3): interaction -0.017, 95% CI
[-0.022, -0.012] — combined is best but subadditive; the two
mechanisms overlap (both remove weak sites toward the same
attractor). Lock-in confirmed (C4): self-knowing with a
traumatized own-snapshot reference preserves the cluster
(weak 3.04 vs 2.34, flipped fraction 0.160 vs 0.312; at
a_self 0.30 flipped fraction 0.074, cf. v0.1.0 majority
repair 0.073) — self-observation of a wounded pattern
freezes it; the reference must carry the healthy pattern.
Combined still trails the never-traumatized benchmark
(no_shock CI 0.678) at g100. Robustness seed 404: same
ordering and same C3 FAIL; C7 shuffled-reference sub-claim
fails by 0.001 (shuffled CI 0.462 vs trauma + 0.03 bar
0.461) — permutation-dependent, seed-sensitive.

## v0.3.0 — Crystallization rhythm (seed 505, 7/8; robustness seed 606, 6/8)

Jean's fragment (2026-12-13): "Crystallization flick tic tac
tine interaction" — does rhythm change crystallization?
Flick = pulsed self-knowing pinning (duty 50%, dwell
T = 1..32 generations), tic-tac = alternating healthy/own
reference, impulse = one strong generation every P. Baseline
steady combined CI 0.593 replicates v0.2.0. Dose-matched
flick CI(T): 0.602/0.598/0.603/0.606/0.604 at T1-16, 0.622
at T32. No interior resonance (C3 FAIL, both seeds): the
curve is flat then jumps at long dwell (T32 - T1 +0.019
scored, +0.022 robustness) — sustained on-blocks at double
amplitude crystallize more, a period effect but not a
resonance peak. The small T1-16 flick gain over steady
(+0.009 scored) does NOT replicate in robustness (+0.000,
C2 FAIL there) — seed-sensitive, unresolved. Tic-tac beats
steady mixed reference by +0.009 in both seeds (C5):
alternation itself helps, though tic-tac (0.558-0.566)
stays below steady healthy pinning. Half-dose peak-matched
flick (0.553-0.568) never compensates for lost dose (C6).
Impulse arms rise steeply with period (P4 0.617, P8 0.696,
P16 0.773, founder 0.778) — amplitude nonlinearity/
saturation by construction, not pure rhythm (C7, confound
stated in prereg). Shuffled-reference flick falls below
flipped-only (C8): rhythm without information does not
crystallize.

## v0.4.0 — Hunt for resonance (seed 707, 5/8; robustness seed 808, 4/8)

Jean's ask (2026-12-13): "How to make 8/8 test ok. Explore
all possible for Do all logic for maximum scientific
outcomes". Honest frame: v0.3.0 bars were not moved and
v0.3.0 was not re-scored; 8/8 there would have required an
interior dwell peak beating T1 and T32 by >= 0.005. v0.4.0
explored every legitimate resonance mechanism in six
blocks: duty cycle at long dwell, amplitude x period
surface (amp 0.15-0.60 x dwell 1-32), finer dwells 20-64 at
cycle-complete horizons, intrinsic-timescale matching
(kappa 0.05/0.10/0.20, sigma 0.35/0.50/0.70), lived-
reference refresh rhythm, rhythm x noise, and C2 at pop
1024. Resonance is absent everywhere explored: no interior
ridge on the surface (D2 FAIL both seeds; best interior
margins over the nearer endpoint <= +0.006) and no
timescale-matched moving peak (D3 FAIL both seeds). The
v0.3.0 T32 jump is explained (D1 PASS both seeds): finer
T32 diff vs steady is +0.012 at g100 but -0.011 at the
cycle-complete horizon H192 (robustness +0.023 / -0.007) —
finite-horizon dose/phase imbalance, plus amplitude
concentration at matched dose (duty25 amp0.60 beats
duty75 amp0.20 by +0.026 scored / +0.009 robustness; full
duty ordering D5 passes scored, fails robustness on the
duty50/duty75 step). C2 is resolved (D4 PASS both seeds):
dose-matched flick T1-16 beats steady by +0.0054, 95% CI
[+0.0022, +0.0087] at pop 1024 (robustness +0.0047) — a
real, small rhythm gain, not resonance. Lived reference
(population-best, no founder information) beats never-
refresh by +0.025/+0.029 and trails the exact founder by
-0.055/-0.042; refresh-period sub-claim D6 fails scored
(T64 as good as T1-16 at pop 160) and passes robustness —
seed/pop-sensitive. Nulls D7 pass scored (shuffled
-0.031/-0.027 vs flipped-only), fail robustness marginally
(+0.003/+0.008). Best legitimate dose-matched configuration
(D8 PASS both seeds, best-of-set bias disclosed): scored
on32_duty25_amp060 (32 generations on at 0.60, 96 off;
gain +0.015 over steady), robustness surface
flick_amp0.30_T2 (+0.021). Rhythm x noise: at sigma 0.70
flick hurts (-0.028) and long off-blocks are catastrophic
(T32 CI 0.197 vs steady 0.331); at sigma 0.35 flick gains
+0.005. Clean negative on resonance, mechanism identified:
that is the maximum-scientific-outcome answer, not 8/8 by
moving bars.

## v0.5.0 — Linked traumas, eureka, rank, rewards + competition (seed 909, 6/8; robustness seed 1010, 7/8)

Jean's idea (2026-12-14): "Does an super intelligence
membrane can create multiple link traumas for higher
crystallize output eureka moments and higher self-knowing
performance rank achievements. Also explore rewards +
competition efficiency system in self-knowing". The
"super intelligence membrane" is the v0.2.0 combined system
(targeted flips + self-knowing toward the healthy
reference). Multiple linked vs unlinked weak clusters,
matched weak count 6: linked geometries finish higher
under combined treatment (E1 linked mean - single +0.013,
E2 linked - unlinked +0.032, both PASS) — but the honest
reading is geometry, not challenge-driven crystallization:
linked3 starts highest at g0 (CI 0.361, Hamming 6) and
gain-from-g0 does not favour linked (linked gains
+0.302/+0.292 vs unlinked +0.319/+0.288). At matched weak
count, cluster linkage does not accelerate crystallization.
Eureka jumps (1-gen CI gain >= 0.05) are real and specific:
~3.8/lineage in combined trauma arms vs 2.8 untreated and
0.36 no-shock (E3 PASS), mean size ~0.08, median timing
g32-44 combined vs g50-59 untreated. Rank achievements do
NOT materialize (E4 FAIL): trauma-descendant rank
percentile is flat g10->g200 (+0.028, bar 0.10), only
3.7% of linked2 lineages overtake the no-shock median,
no-shock stays top-ranked (0.777). Rewards + competition:
tournament selection is far more dose-efficient than
independent self-knowing at identical total dose (AUC
+0.134, CI200 0.769 vs 0.607, generations to CI 0.60:
41 vs 167; E5 PASS) — bought with diversity collapse
(0.013 vs 0.185; E7 PASS). Dose allocation: need-based
(rescue the weak) beats reward-proportional
(rich-get-richer) without selection (+0.015 AUC), and
allocation is irrelevant under tournament (spread 0.002;
E6 PASS). Null E8 FAILS narrowly: shuffled-reference
tournament reaches CI200 0.750, only -0.018 below healthy
(bar -0.020) and +0.143 above independent healthy —
selection alone, even with a meaningless reference, does
most of the work; reference information adds speed (AUC
0.632 vs 0.671), not the endpoint. Robustness seed 1010
scores 7/8: same E4 rank FAIL (+0.028, overtake 7.3%),
E8 passes there (-0.053) — the scored E8 miss is
seed-sensitive, the rank verdict is not.

## Files

- `prereg_v0.1.0.md` — frozen claims C1-C10, falsification
  criteria, pilot values (seed 99, grid-ranging only).
- `genflip.py` — simulation module (self-contained).
- `run_v010.py` — scored run, seed 101
  (`~/workspace/.py311/bin/python3.11 run_v010.py`).
  Robustness seed 202 kept out of the package.
- `test_genflip.py` — pytest suite.
- `results_v0.1.0.md` / `.json` — measured results.
- `prereg_v0.2.0.md` — frozen claims C1-C8, pilot seed 199.
- `selfknow.py` — v0.2.0 paired-lineage arms (imports
  genflip.py; v0.1.0 files intact).
- `run_v020.py` — scored run, seed 303. Robustness seed 404
  kept out of the package.
- `test_selfknow.py` — pytest suite.
- `results_v0.2.0.md` / `.json` — measured results.
- `prereg_v0.3.0.md` — frozen claims C1-C8, pilot seed 299.
- `flick.py` — v0.3.0 rhythm arms (imports genflip.py and
  selfknow.py; earlier files intact).
- `run_v030.py` — scored run, seed 505. Robustness seed 606
  kept out of the package.
- `test_flick.py` — pytest suite.
- `results_v0.3.0.md` / `.json` — measured results.
- `prereg_v0.4.0.md` — frozen claims D1-D8, pilot seed 199.
- `resonance.py` — v0.4.0 six-block exploration (imports
  genflip.py and selfknow.py; earlier files intact).
- `run_v040.py` — scored run, seed 707. Robustness seed 808
  kept out of the package.
- `test_resonance.py` — pytest suite.
- `results_v0.4.0.md` / `.json` — measured results.
- `prereg_v0.5.0.md` — frozen claims E1-E8, pilot seed 399.
- `superintel.py` — v0.5.0 linked-trauma / eureka / rank /
  competition arms (imports genflip.py and selfknow.py;
  earlier files intact).
- `run_v050.py` — scored run, seed 909. Robustness seed
  1010 kept out of the package.
- `test_superintel.py` — pytest suite.
- `results_v0.5.0.md` / `.json` — measured results.

## Honest limits

Classical toy only. "Trauma", "generations", "specimen",
"synergy", "evolution", "self-knowing", "crystallize", "DNA",
"flick", "tic-tac" are metaphors for pattern-copying
dynamics. NO claims about real trauma, genetics,
epigenetics, psychology, consciousness, or human evolution.
One lattice, one shock geometry, one operating point (v0.4.0 varies kappa,
sigma, amplitude, duty cycle and dwell around it); the
healthy reference is the exact founder pattern
(information-carrying control, not a demonstrated physical
mechanism); the lived reference is population-best by
weak/walls (no founder information) but selection is a
designed mechanism. Impulse arms (v0.3.0) confound period
with amplitude by construction. v0.4.0 D8 is best-of-set
with selection bias by construction.

## Licence

AGPL-3.0-only. Copyright (c) 2026 Jean-Francois Brisson
(Spark AI NLP).
