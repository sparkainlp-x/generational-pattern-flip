<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.5.0 — Linked traumas, eureka, rank, rewards + competition

Seed 909. Score: **6/8 claims PASS** (E1 PASS, E2 PASS, E3 PASS, E4 FAIL, E5 PASS, E6 PASS, E7 PASS, E8 FAIL).
Preregistration: `prereg_v0.5.0.md` (frozen BEFORE measuring).

## Headline contrasts

- E1 challenge bonus (linked mean - single, combined CI200): +0.0127 95% CI [0.0038, 0.0217] (bar >= 0.010)
- E2 linked vs unlinked: +0.0323 95% CI [0.0253, 0.0392] (bar >= 0.015)
- E3 eureka: combined-none +0.979/lineage, combined-no_shock +3.435
- E4 rank: trauma rank g200-g10 +0.028, linked2 overtake fraction 0.036
- E5 competition AUC diff +0.1343 at dose ratio 1.0
- E6 allocation: independent need-reward +0.0146, tournament spread 0.0021
- E7 diversity: tournament 0.0125 vs independent 0.1846
- E8 null: shuffled-healthy tournament -0.0184, shuffled-independent +0.1429

## Block A — geometry x treatment (pop 192, g200)

| arm | CI g0 | CI g100 | CI g200 | gain | weak | flipped | eureka/lineage | eureka size | median gen |
|---|---|---|---|---|---|---|---|---|---|
| single__combined | 0.340 | 0.602 | 0.618 | +0.278 | 0.21 | 0.948 | 3.67 | 0.0815 | 40.0 |
| single__flipped | 0.340 | 0.517 | 0.512 | +0.172 | 0.65 | 0.807 | 3.24 | 0.0805 | 51.0 |
| single__none | 0.340 | 0.454 | 0.454 | +0.113 | 1.43 | 0.573 | 2.64 | 0.079 | 58.0 |
| linked2__combined | 0.306 | 0.583 | 0.608 | +0.302 | 0.22 | 0.948 | 3.90 | 0.08 | 44.0 |
| linked2__flipped | 0.306 | 0.498 | 0.495 | +0.190 | 0.59 | 0.844 | 3.45 | 0.0793 | 53.0 |
| linked2__none | 0.306 | 0.429 | 0.427 | +0.122 | 1.40 | 0.578 | 2.69 | 0.0777 | 59.0 |
| unlinked2__combined | 0.292 | 0.581 | 0.611 | +0.319 | 0.18 | 0.969 | 4.03 | 0.0811 | 38.0 |
| unlinked2__flipped | 0.292 | 0.488 | 0.496 | +0.205 | 0.53 | 0.849 | 3.66 | 0.0807 | 49.0 |
| unlinked2__none | 0.292 | 0.428 | 0.441 | +0.149 | 1.31 | 0.661 | 3.14 | 0.0787 | 58.0 |
| linked3__combined | 0.361 | 0.647 | 0.653 | +0.292 | 0.20 | 0.953 | 4.11 | 0.0846 | 32.0 |
| linked3__flipped | 0.361 | 0.568 | 0.550 | +0.189 | 0.40 | 0.917 | 3.97 | 0.0832 | 44.0 |
| linked3__none | 0.361 | 0.493 | 0.480 | +0.119 | 1.29 | 0.615 | 3.16 | 0.0826 | 50.0 |
| unlinked3__combined | 0.299 | 0.542 | 0.586 | +0.288 | 0.17 | 0.969 | 3.27 | 0.0793 | 42.0 |
| unlinked3__flipped | 0.299 | 0.456 | 0.463 | +0.164 | 0.53 | 0.875 | 3.01 | 0.0794 | 56.0 |
| unlinked3__none | 0.299 | 0.400 | 0.403 | +0.105 | 1.44 | 0.552 | 2.45 | 0.0765 | 59.0 |
| no_shock__combined | 0.778 | 0.736 | 0.699 | -0.079 | 0.14 | 0.969 | 0.36 | 0.0805 | 141.0 |
| no_shock__flipped | 0.778 | 0.694 | 0.627 | -0.151 | 0.28 | 0.922 | 0.69 | 0.0792 | 133.5 |
| no_shock__none | 0.778 | 0.683 | 0.602 | -0.176 | 0.59 | 0.844 | 0.40 | 0.0801 | 142.0 |

## Rank percentile (pooled combined)

| geometry | g10 | g50 | g100 | g200 | overtake g200 |
|---|---|---|---|---|---|
| single | 0.484 | 0.455 | 0.460 | 0.455 | 0.0677 |
| linked2 | 0.366 | 0.367 | 0.398 | 0.418 | 0.0365 |
| unlinked2 | 0.313 | 0.395 | 0.384 | 0.425 | 0.0469 |
| linked3 | 0.599 | 0.575 | 0.604 | 0.589 | 0.1302 |
| unlinked3 | 0.320 | 0.297 | 0.274 | 0.336 | 0.0208 |
| no_shock | 0.917 | 0.911 | 0.881 | 0.777 | - |

## Block B — rewards + competition (pop 256, linked2 start)

| arm | CI g100 | CI g200 | AUC | dose | AUC/dose | gens to 0.60 | diversity | best CI |
|---|---|---|---|---|---|---|---|---|
| independent__uniform__healthy | 0.574 | 0.607 | 0.537 | 30.00 | 0.01791 | 167 | 0.185 | 0.778 |
| independent__reward__healthy | 0.564 | 0.600 | 0.531 | 30.00 | 0.01769 | None | 0.192 | 0.778 |
| independent__need__healthy | 0.584 | 0.614 | 0.545 | 30.00 | 0.01818 | 131 | 0.171 | 0.778 |
| tournament__uniform__healthy | 0.720 | 0.769 | 0.671 | 30.00 | 0.02238 | 41 | 0.013 | 0.778 |
| tournament__reward__healthy | 0.724 | 0.769 | 0.674 | 30.00 | 0.02245 | 41 | 0.013 | 0.778 |
| tournament__need__healthy | 0.723 | 0.769 | 0.673 | 30.00 | 0.02243 | 41 | 0.013 | 0.778 |
| tournament__uniform__shuffled | 0.677 | 0.750 | 0.632 | 30.00 | 0.02107 | 61 | 0.028 | 0.778 |

## Honest limits

Classical toy only. "Trauma", "super intelligence", "eureka", "self-knowing", "crystallize", "reward", "competition", "rank" are metaphors for pattern-copying dynamics. NO claims about real trauma, intelligence, consciousness, or psychology. Geometries matched on weak count only; healthy reference is the exact founder pattern (information-carrying control); tournament selection copies whole patterns.
