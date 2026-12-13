<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.1.0 — Generational pattern flip

Date: 2026-12-13. Frozen BEFORE measuring. Scored seed 101
(FRESH); robustness seed 202, kept out of the package.
Pilot: seed 99, grid-ranging only (shock size, coupling,
stress level, flip rate, group coupling); pilot values quoted
below, bars set inside pilot margins.

## Jean's brief (verbatim)

"explore possibilities of miles of years in human history for
creating various patterns ( ex generations traumas) for output
of a new specimens flipping the traumas pattern and have
higher synergy collective evolution influence"

## Mapping (metaphors only)

- Specimen = binary pattern on a 48-cell honeycomb torus
  (6x8 axial, degree 6) of phase oscillators; mechanics
  reimplemented self-contained from the DNA fecundity
  membrane package. Weak site = <= 1 same-bit neighbour
  (v0.15.0/v0.16.0 weak-site law: weak-site count causally
  governs copying survival, AUC 0.877-0.893, intervention
  beta_weak = -0.057 viable/site).
- Generations = lineage copying: child = decode(relax(
  parent*pi + N(0, sigma_copy))); viable = fidelity vs
  parent >= 0.90. Hundreds of generations honour "miles of
  years" as metaphor only.
- Ancestral trauma = checkerboard patch (q in {1,2},
  r in 0..6) stamped into the blocky stripe founder:
  weak count 6, clustered. Scattered control = greedy
  isolated flips (graph distance >= 2) matched to weak
  count 6, unclustered. No-shock control = founder
  (weak 0). Shuffled control = bit permutation of trauma
  (same magnetization, structure destroyed).
- Flipping = specimen reaching weak count <= 1.
  Mechanisms: (a) spontaneous targeted flips of one weak
  site, rate mu = 0.02/specimen/generation; (b) recombination
  (child takes q<3 half from one parent, rest from a random
  partner, then copies); (c) majority-coupled repair
  (copying with target pull ax = 0.3 toward the population
  majority pattern). Control: random-site flips at matched
  rate mu.
- Synergy = (i) group stress: groups of 16, shared stress
  copy (sigma_stress) with coupling g = 0.3 to the group
  circular mean phase, 0/2/4/8/16 flipped (founder-pattern)
  members; minority shielding = unflipped members' viability
  rising with flipped minority. (ii) selection: 25% flipped
  (founder-pattern, lineage-tagged) in a trauma population,
  stress resampling from viable survivors every 10
  generations vs neutral control.

## Frozen design

kappa = 0.10, a = 1, dt = 0.1, steps = 100 (tau = 10;
dt = 0.1 decode-identical to dt = 0.05/200 on pilot check),
sigma_copy = 0.5, sigma_stress = 1.0, viable F >= 0.90.
Inheritance: pop 192/arm, 300 generations, neutral copying.
Mechanisms: pop 192/arm, 200 generations, all-trauma start.
Stress single: 1024 trials/pattern. Group: 200 groups of 16
per flipped count. Selection: pop 384, 200 generations,
stress every 10. Estimated runtime ~10 min scored.

Pilot (seed 99) reference values: trauma weak 5.91/3.40/2.43
at g1/50/100 vs founder 0/0.20/0.47; flipped fraction g100:
none 0.336, targeted 0.633, random 0.219, recomb 0.293,
majority 0.078; stress viability founder 0.559, trauma
0.418; group viability 0.582 (0/16) to 0.714 (16/16),
unflipped-member viability 0.582 -> 0.567 at 4/16;
selection flipped-tag fraction g100 stress 0.367 vs
control 0.250, decaying by g200 (0.219, exploratory).

## Frozen claims

- C1 INHERITANCE: trauma excess weak count over founder at
  generation 100 >= 0.8, and excess half-life within
  [20, 200] generations.
- C2 CLUSTERING: excess half-life ratio trauma/scattered
  outside [0.75, 1.33] (clustering itself changes
  persistence, direction reported either way).
- C3 TARGETED FLIPPING: flipped fraction at g100,
  targeted >= none + 0.15.
- C4 RANDOM CONTROL: random-site flips g100 <= none + 0.05
  (targeting, not flip rate, does the work).
- C5 MAJORITY LOCK-IN: majority repair g100 <= none - 0.10
  (majority coupling preserves the ancestral pattern,
  trauma included).
- C6 RECOMBINATION: recomb g100 <= none + 0.05 (no
  acceleration from mixing alone).
- C7 FLIPPED ADVANTAGE: stress viability founder >=
  trauma + 0.08, and shuffled < trauma.
- C8 GROUP COMPOSITION: group viability 16/16 flipped >=
  0/16 + 0.08, adjacent inversions across 0/2/4/8/16
  <= 0.03.
- C9 MINORITY SHIELDING (predicted absent): unflipped-
  member viability at 4/16 flipped <= 0/16 value + 0.02.
  Group gains are compositional, not shielding.
- C10 SELECTION: flipped-tag fraction at g100 under
  periodic stress >= control + 0.05.

## Falsification criteria (stated in advance)

- If C1 fails, the stamped cluster does not meaningfully
  inherit in this toy; the generational framing collapses
  to single-generation weak-site mechanics.
- If C3 fails while C4 passes, targeted flipping is not a
  mechanism beyond drift; if C4 fails, flip rate alone
  explains emergence and targeting claims die.
- If C5 fails in the opposite direction (majority repair
  accelerates flipping past none), the lock-in reading is
  wrong and majority coupling is a repair channel here.
- If C9 fails (unflipped members gain > 0.02 from a flipped
  minority), minority shielding exists in the toy and the
  compositional-only reading is falsified.
- If C10 fails, flipped specimens have no collective
  evolutionary influence via selection in this regime.

## Honest limits

Classical toy only. "Trauma", "generations", "specimen",
"synergy", "evolution" are metaphors for pattern copying
dynamics. NO claims about real trauma, genetics,
epigenetics, psychology, or human evolution. One lattice,
one shock geometry, one operating point.
