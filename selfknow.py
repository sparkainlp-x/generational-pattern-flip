# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Generational pattern flip v0.2.0: self-knowing x flipping.

Jean's hypothesis (2026-12-13): "Output of self-knowing is
more crystallize after generation of traumas and higher self
Knowing DNA combined"

Mapping (metaphors only): descendants of the v0.1.0 ancestral
shock carry the inherited weak cluster ("generation of
traumas"); "flipped" specimens have weak count <= 1, reached
here by targeted weak-site flip events as in v0.1.0;
"self-knowing" = the specimen carries a reference copy of a
pattern and is pinned toward it during copying/relaxation
(self-observation, cf. the self-observing calibrator), with
two reference variants: (a) own current pattern snapshot,
(b) the flipped/healthy (founder) pattern; "more crystallize
output" is read out as fidelity to the healthy pattern,
weak-site count, wall count (order), stress viability, and
generational drift, combined into one primary crystallization
index defined in prereg_v0.2.0.md.

Arms are paired lineages: identical founders and common
random numbers (pre-generated copy noise and flip uniforms
shared across arms), so per-lineage paired differences and
the superadditivity interaction are estimable.

Classical toy only. NO claims about real trauma, genetics,
consciousness, or psychology.
"""

import numpy as np

import genflip as gf

N = gf.N
EDGES = N * 6 // 2          # 144 undirected edges, degree 6
MU_FLIP = gf.MU_FLIP        # targeted flip rate, as v0.1.0
A_SELF_PRIMARY = 0.15       # set by pilot grid-ranging (seed 199)
A_SELF_HIGH = 0.30          # sweep value, 2x primary
STRESS_REPS = 4             # stress copies per specimen at endpoint

# arm name -> (start, targeted flips?, reference, a_self)
# reference: None / "own" / "healthy" / "shuffled"
ARMS = {
    "trauma_only": ("trauma", False, None, 0.0),
    "flipped_only": ("trauma", True, None, 0.0),
    "self_own": ("trauma", False, "own", A_SELF_PRIMARY),
    "self_healthy": ("trauma", False, "healthy", A_SELF_PRIMARY),
    "combined_healthy": ("trauma", True, "healthy", A_SELF_PRIMARY),
    "combined_own": ("trauma", True, "own", A_SELF_PRIMARY),
    "no_shock": ("founder", False, None, 0.0),
    "shuffled_ref": ("trauma", False, "shuffled", A_SELF_PRIMARY),
    "self_own_hi": ("trauma", False, "own", A_SELF_HIGH),
    "self_healthy_hi": ("trauma", False, "healthy", A_SELF_HIGH),
    "combined_healthy_hi": ("trauma", True, "healthy", A_SELF_HIGH),
}


def wall_counts(bits):
    """Per-specimen discordant-edge (domain wall) count."""
    disc = (bits[:, gf.ADJ] != bits[:, :, None]).sum(axis=(1, 2))
    return disc // 2


def crystallization(bits, founder):
    """Primary crystallization index per specimen:
    CI = fidelity_to_founder - weak/N - walls/EDGES.
    Returns (ci, fidelity, weak, walls) arrays."""
    fidelity = np.mean(bits == founder, axis=1)
    weak = gf.weak_counts(bits).astype(float)
    walls = wall_counts(bits).astype(float)
    ci = fidelity - weak / N - walls / EDGES
    return ci, fidelity, weak, walls


def _copy_step(bits, noise, target, ax):
    raw = (bits * np.pi + noise) % (2 * np.pi)
    return gf.decode(gf.relax(raw, target=target, ax=ax))


def run_arms(seed, pop=512, gens=200, arms=None, a_self_primary=None,
             a_self_high=None):
    """Paired-lineage run of all arms under common random numbers.

    Returns dict arm -> metrics: per-specimen CI/components at
    generations 10/50/100/200 (as available), flipped fraction
    and patch retention trajectories at those generations,
    mean drift over generations 51-100, and per-specimen stress
    viability at generation 100 (stress copy WITHOUT pinning:
    measures the crystallized pattern itself)."""
    rng = np.random.default_rng(seed)
    founder = gf.founder_pattern()
    trauma = gf.trauma_pattern()
    shuffled_ref = rng.permutation(founder)
    # Common random numbers, shared by every arm.
    copy_noise = rng.normal(0, gf.SIGMA_COPY, (gens, pop, N))
    flip_hit = rng.random((gens, pop))
    flip_pick = rng.random((gens, pop))
    stress_noise = rng.normal(0, gf.SIGMA_STRESS,
                               (STRESS_REPS, pop, N))

    arm_defs = dict(ARMS)
    if a_self_primary is not None or a_self_high is not None:
        lo = A_SELF_PRIMARY if a_self_primary is None else a_self_primary
        hi = A_SELF_HIGH if a_self_high is None else a_self_high
        for name, (start, flips, ref, _a) in arm_defs.items():
            if ref is not None:
                arm_defs[name] = (start, flips, ref,
                                  hi if name.endswith("_hi") else lo)
    names = list(arms) if arms else list(arm_defs)
    checkpoints = [g for g in (10, 50, 100, 200) if g <= gens]

    out = {}
    for name in names:
        start, flips, ref, a_self = arm_defs[name]
        bits = np.tile(trauma if start == "trauma" else founder,
                       (pop, 1))
        if ref == "healthy":
            fixed_target = founder * np.pi
        elif ref == "shuffled":
            fixed_target = shuffled_ref * np.pi
        else:
            fixed_target = None
        snaps = {}
        drift_sum, drift_n = 0.0, 0
        stress_via = None
        for g in range(1, gens + 1):
            prev = bits
            if ref == "own":
                target = prev * np.pi     # own snapshot reference
            else:
                target = fixed_target
            bits = _copy_step(prev, copy_noise[g - 1], target,
                              a_self if ref else 0.0)
            if flips:
                hit = flip_hit[g - 1] < MU_FLIP
                if hit.any():
                    same = (bits[:, gf.ADJ]
                            == bits[:, :, None]).sum(axis=2)
                    for i in np.where(hit)[0]:
                        weak_sites = np.where(same[i] <= 1)[0]
                        if len(weak_sites):
                            pick = int(flip_pick[g - 1, i]
                                       * len(weak_sites))
                            bits[i, weak_sites[pick]] ^= 1
            if 51 <= g <= 100:
                drift_sum += float(np.mean(bits != prev))
                drift_n += 1
            if g in checkpoints:
                ci, fid, weak, walls = crystallization(bits, founder)
                snaps[g] = {
                    "ci": ci, "fidelity": fid, "weak": weak,
                    "walls": walls,
                    "flipped_fraction": float(np.mean(
                        weak <= gf.FLIPPED_WEAK_MAX)),
                    "patch_retention": float(np.mean(
                        bits[:, gf.PATCH] == trauma[gf.PATCH])),
                }
            if g == 100:
                via = np.zeros(pop)
                for r in range(STRESS_REPS):
                    child = _copy_step(bits, stress_noise[r],
                                       None, 0.0)
                    via += gf.viability(child, bits)
                stress_via = via / STRESS_REPS
        out[name] = {
            "snapshots": snaps,
            "drift_51_100": drift_sum / drift_n if drift_n else None,
            "stress_viability_g100": stress_via,
        }
    return out


def paired_diff(a, b):
    """Mean paired difference a-b with normal-approx 95% CI."""
    d = np.asarray(a, dtype=float) - np.asarray(b, dtype=float)
    mean = float(d.mean())
    se = float(d.std(ddof=1) / np.sqrt(len(d)))
    return {"mean": mean, "se": se,
            "ci95": [mean - 1.96 * se, mean + 1.96 * se],
            "sd": float(d.std(ddof=1))}


def interaction(combined, flipped, self_only, trauma):
    """Superadditivity interaction per lineage:
    (combined - trauma) - [(flipped - trauma) + (self - trauma)]
    = combined - flipped - self + trauma. Paired mean + 95% CI."""
    vals = (np.asarray(combined, dtype=float)
            - np.asarray(flipped, dtype=float)
            - np.asarray(self_only, dtype=float)
            + np.asarray(trauma, dtype=float))
    mean = float(vals.mean())
    se = float(vals.std(ddof=1) / np.sqrt(len(vals)))
    return {"mean": mean, "se": se,
            "ci95": [mean - 1.96 * se, mean + 1.96 * se],
            "sd": float(vals.std(ddof=1))}
