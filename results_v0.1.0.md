<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Results v0.1.0 — Generational pattern flip

Seed 101. Score: **8/10 claims PASS** (C1 PASS, C2 FAIL, C3 PASS, C4 PASS, C5 PASS, C6 PASS, C7 FAIL, C8 PASS, C9 PASS, C10 PASS).
Preregistration: `prereg_v0.1.0.md` (frozen BEFORE measuring).

## Inheritance

- Trauma excess weak count over founder at g100: 2.057
- Excess half-life: trauma 57.6 gens, scattered 61.5 gens, ratio 0.937
- Weak count at g1/50/100/300: trauma 5.90/3.35/2.43/1.49; founder 0.01/0.16/0.37/0.70; scattered 5.90/3.55/2.46/1.27
- Patch retention (trauma lineage) g100/g300: 0.740/0.555

## Flipping mechanisms (flipped fraction, weak <= 1)

- none: g10 0.005, g50 0.109, g100 0.312, g200 0.479
- targeted: g10 0.021, g50 0.370, g100 0.604, g200 0.760
- random: g10 0.000, g50 0.125, g100 0.250, g200 0.302
- recomb: g10 0.005, g50 0.120, g100 0.344, g200 0.427
- majority: g10 0.000, g50 0.005, g100 0.073, g200 0.224

## Stress viability (single specimen)

- founder 0.537, trauma 0.413, scattered 0.358, shuffled 0.420

## Group synergy (groups of 16, shared stress)

- 0/16 flipped: group viability 0.585, unflipped members 0.585
- 2/16 flipped: group viability 0.583, unflipped members 0.575
- 4/16 flipped: group viability 0.623, unflipped members 0.590
- 8/16 flipped: group viability 0.623, unflipped members 0.551
- 16/16 flipped: group viability 0.718

## Selection (flipped-tag fraction, 25% start)

- stress: g50 0.427, g100 0.396, g200 0.346
- control: g50 0.250, g100 0.250, g200 0.250

## Honest limits

Classical toy only. "Trauma", "generations", "specimen",
"synergy", "evolution" are metaphors for pattern-copying
dynamics. NO claims about real trauma, genetics, epigenetics,
psychology, or human evolution. One lattice, one shock
geometry, one operating point.
