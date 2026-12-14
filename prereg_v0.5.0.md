<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration v0.5.0 — Linked traumas, eureka, rank, rewards + competition

Date: 2026-12-14. Frozen BEFORE scored measuring. Scored
seed 909 (FRESH); robustness seed 1010, kept out of the
package. Pilot: seed 399, Block A pop 64 / Block B pop 128,
grid-ranging only; pilot values quoted below, bars set
inside pilot margins. Earlier files intact; mechanics in
superintel.py. Local only, not pushed.

## Jean's idea (verbatim)

"Does an super intelligence membrane can create multiple
link traumas for higher crystallize output eureka moments
and higher self-knowing performance rank achievements.
Also explore rewards + competition efficiency system in
self-knowing"

## Translation (metaphors only)

- "Super intelligence membrane" = the v0.2.0 combined
  system: targeted weak-site flips (mu = 0.02) + self-knowing
  pinning toward the healthy/founder reference at
  a_self = 0.15.
- "Multiple linked traumas" = ancestral shocks stamping
  multiple checkerboard weak clusters, linked (adjacent
  clusters, min graph distance 1) vs unlinked (distance
  >= 2), matched total weak count 6 (the v0.1.0 single
  value). Geometries (weak / Hamming-to-founder / walls /
  CI at g0): single 6/7/56/0.340; linked2 6/8/58/0.306;
  unlinked2 6/8/60/0.292; linked3 6/6/56/0.361;
  unlinked3 6/9/56/0.299; no_shock 0/0/32/0.778. Weak count
  is matched exactly; Hamming/walls/CI0 differ slightly and
  are disclosed — gain-from-g0 is reported alongside final
  CI so geometry confounds stay visible.
- "Eureka moments" = sudden per-lineage CI jumps: primary
  1-generation gain >= 0.05; secondary 5-generation gain
  >= 0.08. Rate, size, timing, weak count before the jump.
- "Performance rank achievements" = rank percentile of each
  geometry's lineages in the pooled combined-treatment
  population at g10/50/100/200, and the fraction of
  trauma-descendant lineages above the no-shock median.
- "Rewards + competition efficiency" = fixed-population
  tournament selection every 10 generations (each offspring
  slot copies the higher-CI of two drawn parents) vs
  independent lineages, crossed with self-knowing dose
  allocation at matched total dose (mean 0.15/specimen/gen):
  uniform, reward-proportional (dose ~ exp(4*(CI-mean CI)),
  rich-get-richer), need-based (dose ~ 1+weak, rescue the
  weak). Efficiency = CI area-under-curve and final CI per
  unit total dose; generations for population mean CI to
  reach 0.60; diversity cost = mean pairwise Hamming.

## Design

Block A: 6 geometries x 3 treatments (combined / flipped
only / none), pop 192/arm, 200 generations, paired lineages
under common random numbers. Block B: start linked2,
combined treatment, 2 selection x 3 allocation + shuffled-
reference tournament-uniform null, pop 256/arm, 200
generations, common random numbers incl. tournament draws.
CI = fidelity_to_founder - weak/48 - walls/144, recorded
every generation (eureka/rank trajectories). Pilot runtime
94 s + 81 s at reduced pops; scored estimated ~8 CPU-min;
blocks run in parallel (2 workers), assembly fixed.

Pilot (seed 399) headline values: combined CI200 single
0.633, linked2 0.629, unlinked2 0.631, linked3 0.668,
unlinked3 0.596, no_shock 0.714. Eureka rate/lineage:
combined trauma arms 3.2-4.3, none arms 2.6-3.5,
no_shock combined 0.44. Block B AUC (mean CI over gens):
independent uniform/reward/need 0.543/0.535/0.548;
tournament 0.664/0.666/0.668; shuffled tournament 0.615.
Tournament CI200 0.769 vs independent 0.616 at identical
total dose 30.0; diversity 0.009 vs 0.163.

## Frozen claims E1-E8

- E1 (CHALLENGE BONUS): mean combined CI200 over linked
  geometries (linked2, linked3) minus single combined
  CI200 >= 0.010. (Pilot +0.016; note linked3 starts
  highest at g0 — gain-from-g0 reported; if E1 passes only
  via g0 advantage, that is stated, not hidden.)
- E2 (LINKED vs UNLINKED): mean of paired-geometry
  contrasts [(linked2-unlinked2), (linked3-unlinked3)]
  combined CI200 >= 0.015. (Pilot +0.035.)
- E3 (EUREKA): mean eureka rate over the five trauma
  geometries under combined minus under none >= 0.5 per
  lineage (pilot ~+1.0) AND combined trauma mean minus
  no_shock combined >= 2.0 (pilot ~+3.4). Sudden jumps are
  a trauma-descendant phenomenon amplified by treatment.
- E4 (RANK MOBILITY): pooled combined population: mean
  rank percentile of the five trauma geometries at g200
  minus at g10 >= 0.10, AND fraction of linked2 combined
  lineages above the no_shock combined median at g200
  >= 0.15 (overtaking exists even if the mean trails).
- E5 (COMPETITION EFFICIENCY): tournament-uniform AUC
  minus independent-uniform AUC >= 0.05 at matched total
  dose (dose totals within 1%). (Pilot +0.121.)
- E6 (ALLOCATION): independent need-based AUC minus
  reward-proportional AUC >= 0.005 (pilot +0.013: rescue
  the weak beats rich-get-richer without selection) AND
  tournament allocation spread (max-min AUC over the three
  allocations) <= 0.010 (pilot 0.004: allocation is
  irrelevant once selection acts).
- E7 (DIVERSITY COST): tournament-uniform final diversity
  <= 0.3 x independent-uniform diversity. (Pilot 0.009 vs
  0.163.) Competition's efficiency is bought with collapse
  of population diversity.
- E8 (NULL UNDER COMPETITION): shuffled-reference
  tournament CI200 <= healthy tournament CI200 - 0.020
  (pilot -0.056: reference information still matters) AND
  shuffled tournament CI200 >= independent-uniform
  healthy CI200 + 0.020 (pilot +0.097: selection alone,
  even with a meaningless reference, beats independent
  self-knowing).

Secondary readouts (no bars): full arm tables CI100/CI200,
gain from g0, flipped fraction; eureka size/timing/weak-
before and 5-gen rates by arm; rank percentiles by geometry
and generation; overtaking fractions; Block B CI100/CI200,
AUC per dose, generations to mean CI 0.60, diversity;
paired CIs for headline contrasts.

## Falsification criteria (stated in advance)

- If E1/E2 fail, linked multiplicity confers no
  crystallization advantage at matched weak count; more
  clusters is just more damage (or neutral), and
  "challenge-driven crystallization" dies in this toy.
- If E3 fails, eureka jumps are not amplified by the
  combined treatment / not specific to trauma descendants.
- If E5 fails, competition does not improve dose
  efficiency; independent self-knowing stands.
- If E6 first part reverses, reward-proportional allocation
  is the efficient rule; if second part fails, allocation
  matters even under selection.
- If E8 second part fails, selection without reference
  information gains nothing and the competition effect is
  information-driven, not selection-driven.

## Honest limits

Classical toy only. "Trauma", "super intelligence",
"eureka", "self-knowing", "crystallize", "reward",
"competition", "rank" are metaphors for pattern-copying
dynamics. NO claims about real trauma, intelligence,
consciousness, or psychology. One lattice; geometries
matched on weak count only (Hamming/walls/CI0 differ,
disclosed); healthy reference is the exact founder pattern
(information-carrying control); tournament selection copies
whole patterns (no recombination/mutation beyond copy noise
and targeted flips); dose allocation rules are designed
mechanisms, caps and exponents chosen a priori.
