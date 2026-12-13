<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.2.0 — Self-knowing x flipping

Date: 2026-12-13. Frozen BEFORE measuring. Scored seed 303
(FRESH); robustness seed 404, kept out of the package.
Pilot: seed 199, grid-ranging only (a_self operating point,
pop 256, g100 endpoint); pilot values quoted below, bars set
inside pilot margins. v0.1.0 files intact; mechanics reused
from genflip.py via selfknow.py.

## Jean's hypothesis (verbatim)

"Output of self-knowing is more crystallize after generation
of traumas and higher self Knowing DNA combined"

## Mapping (metaphors only)

- "Generation of traumas" = descendants of the v0.1.0
  ancestral shock (checkerboard patch, weak 6 clustered)
  inheriting the weak cluster through lineage copying.
- "Flipped" = weak count <= 1, reached by targeted weak-site
  flip events (rate mu = 0.02/specimen/generation, as v0.1.0).
- "Self-knowing" = the specimen carries a reference copy of
  a pattern and is pinned toward it during copying/relaxation
  (target pull -a_self*sin(theta - reference), self-
  observation cf. the self-observing calibrator). Two
  reference variants: (a) own current pattern snapshot
  (updated each generation), (b) flipped/healthy (founder)
  pattern, fixed. Pinning strength a_self = 0.15 primary,
  0.30 sweep (pilot grid 0.05-0.45: 0.15 puts self_healthy
  mid-range, not saturated; 0.45 saturates near ceiling).
- "More crystallize output" = primary crystallization index
  per specimen, defined here before measuring:
  CI = fidelity_to_founder - weak/48 - walls/144
  (founder CI 0.778; trauma pattern CI 0.340). Components
  (fidelity, weak, walls), stress viability at g100 (stress
  copy sigma = 1.0 WITHOUT pinning, 4 reps/specimen: measures
  the crystallized pattern itself), and generational drift
  (mean Hamming fraction changed per generation, gens 51-100)
  reported alongside.

## Arms (paired lineages)

Identical founders; common random numbers (pre-generated
copy noise + flip uniforms shared across arms) so per-lineage
paired differences are estimable. Pop 512/arm, 200
generations, primary endpoint g100 (g200 secondary).

1. trauma_only — unflipped, no self-knowing.
2. flipped_only — targeted flips, no pinning.
3. self_own — unflipped + own-snapshot reference, a_self 0.15.
4. self_healthy — unflipped + healthy reference, a_self 0.15.
5. combined_healthy — flips + healthy reference (Jean's
   combined arm, primary).
6. combined_own — flips + own-snapshot reference.
7. no_shock — founder start, no flips/pinning (benchmark).
8. shuffled_ref — unflipped + pinning to a shuffled founder
   reference (matched a_self, no information; control).
9-11. self_own_hi / self_healthy_hi / combined_healthy_hi —
   a_self 0.30 sweep arms.

Pilot (seed 199, pop 256, a_self 0.15, g100): CI trauma
0.438, flipped 0.497, self_own 0.434, self_healthy 0.542,
combined_healthy 0.584, combined_own 0.509, shuffled 0.450,
no_shock 0.671; interaction -0.0173, 95% CI [-0.025, -0.010]
(subadditive in pilot at every a_self in 0.05-0.45);
self_own weak 2.77 vs trauma 2.33, flipped fraction 0.203 vs
0.320, patch retention 0.807 vs 0.742; stress viability
combined 0.509, flipped 0.496, self_healthy 0.489, trauma
0.463; drift combined 0.0012, flipped 0.0015, trauma 0.0014,
self_healthy 0.0011, self_own 0.0009. Power: paired-diff sd
~0.05-0.07 at pop 256; pop 512 gives SE ~0.003 on paired CI
differences, far inside the bars below. Estimated scored
runtime ~8 min.

## Frozen claims (endpoint g100, a_self 0.15 unless stated)

- C1 (H1a COMBINED > FLIPPED): paired mean CI
  combined_healthy - flipped_only >= 0.03. (Pilot +0.087.)
- C2 (H1b COMBINED > SELF-KNOWING): paired mean CI
  combined_healthy - self_healthy >= 0.015. (Pilot +0.042.)
- C3 (H2 SUPERADDITIVITY): interaction per lineage
  I = CI_combined - CI_flipped - CI_self_healthy + CI_trauma
  has paired mean > 0 with 95% CI (normal approx) lower
  bound > 0. Retained as Jean's combined hypothesis test
  although pilot interaction was negative at every a_self;
  bar not softened.
- C4 (H3 LOCK-IN): self_own weak count >= trauma_only weak
  + 0.2 AND self_own flipped fraction <= trauma_only
  flipped fraction - 0.05. Self-knowing with a traumatized
  reference preserves the inherited cluster (cf. v0.1.0
  majority repair 0.073). (Pilot +0.44, -0.117.)
- C5 (H4 STRESS ORDERING): stress viability combined >=
  max(flipped, self_healthy) - 0.005 AND
  min(flipped, self_healthy) >= trauma + 0.01.
  (Pilot 0.509 / 0.496 / 0.489 / 0.463.)
- C6 (H5 STABILITY): drift gens 51-100 combined_healthy
  <= flipped_only - 0.0001 AND <= trauma_only. Self-knowing
  stabilizes the flipped output. Not claimed: lowest drift
  of all arms — pilot self_healthy (0.0011) and self_own
  (0.0009) drift less, own-reference drift suppression being
  the lock-in signature, not crystallization.
  (Pilot combined 0.0012 vs flipped 0.0015, trauma 0.0014.)
- C7 (INFORMATION CONTROL): CI self_healthy >= shuffled_ref
  + 0.04 AND shuffled_ref <= trauma_only + 0.03. Pinning
  strength alone does not crystallize; the reference must
  carry the healthy pattern. (Pilot +0.092, +0.012.)
- C8 (DOSE): CI self_healthy_hi (a_self 0.30) >=
  self_healthy + 0.03 AND combined_healthy_hi >=
  combined_healthy + 0.02. (Pilot +0.097, +0.082.)

Secondary readouts (no bars): g200 CI by arm; combined_own
vs flipped_only (does own-reference help or hinder
flipping); combined_healthy vs no_shock benchmark;
self_own_hi lock-in dose; patch retention by arm.

## Falsification criteria (stated in advance)

- If C1 or C2 fails, the combined arm is not the most
  crystallized output and Jean's combined hypothesis fails
  in this toy at this operating point.
- If C3 fails with interaction <= 0, flipping and healthy-
  reference self-knowing are subadditive (overlapping
  mechanism: both remove weak sites toward the same
  attractor); "combined is best" may stand via C1/C2 but
  "more than the sum" dies.
- If C4 fails in the opposite direction (self_own flips
  faster than trauma_only), own-reference self-knowing is a
  repair channel here and the lock-in reading is wrong.
- If C7 fails because shuffled_ref crystallizes like
  self_healthy, pinning per se, not reference information,
  does the work and the self-knowing interpretation dies.

## Honest limits

Classical toy only. "Trauma", "self-knowing", "crystallize",
"DNA" are metaphors for pattern-copying dynamics. NO claims
about real trauma, genetics, consciousness, or psychology.
One lattice, one shock geometry, one flip rate; healthy
reference is the exact founder pattern (information-carrying
control, not a demonstrated physical mechanism).
