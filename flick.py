# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Generational pattern flip v0.3.0: crystallization rhythm.

Jean's fragment (2026-12-13): "Crystallization flick tic tac
tine interaction"

Interpretation (metaphors only): does RHYTHM change
crystallization? Flick = brief impulses of self-knowing
pinning; tic-tac = alternating reference (healthy / own
snapshot); time interaction = period dependence, possible
resonance with the copying/relaxation timescale. Baseline is
the v0.2.0 combined arm (targeted flips + steady pinning
toward the healthy reference at a_self = 0.15, CI 0.593).

Every arm has targeted flips (mu = 0.02, as v0.1.0/v0.2.0)
except where stated, and a per-generation pinning schedule
(ax_healthy, ax_own, ax_shuffled): force contribution
-ax_ref * sin(theta - reference) summed over references.
T is the dwell (half-period) in generations: flick on for T
generations, off for T; tic-tac healthy for T, own for T.
Dose-matched flick doubles amplitude (0.30 on / 0 off) so
time-averaged pinning equals steady 0.15; peak-matched flick
keeps amplitude 0.15 (half dose). Impulse flicks: one
generation at amplitude 0.15 * P every P generations
(dose-matched). Steady-mixed pins toward healthy and own
simultaneously at 0.075 each (matched dose, mixed content,
no rhythm) to isolate alternation from reference content.

Arms are paired lineages under common random numbers, stacked
into one array for vectorized relaxation. The steady arm
replicates selfknow.py combined_healthy at equal seed/pop/
gens (same RNG stream layout, algebraically identical force
math; agreement to decode-boundary rounding, tested).

Classical toy only. NO claims about real trauma, genetics,
consciousness, or psychology.
"""

import numpy as np

import genflip as gf
import selfknow as sk

N = gf.N
A_SELF = sk.A_SELF_PRIMARY          # 0.15 steady baseline
MU_FLIP = gf.MU_FLIP
STRESS_REPS = sk.STRESS_REPS
FLICK_TS = (1, 2, 4, 8, 16, 32)     # dwell (half-period), gens
TICTAC_TS = (1, 2, 4, 8, 16)
IMPULSE_PS = (4, 8, 16)             # pulse every P generations
SHUFFLED_TS = (2, 8)


def schedule(name, gens):
    """Per-generation pinning coefficients for an arm.

    Returns (gens, 3) array: columns ax_healthy, ax_own,
    ax_shuffled for generations 1..gens."""
    g = np.arange(1, gens + 1)
    ax = np.zeros((gens, 3))
    if name == "steady":
        ax[:, 0] = A_SELF
    elif name == "flipped_only":
        pass
    elif name == "steady_mixed":
        ax[:, 0] = A_SELF / 2
        ax[:, 1] = A_SELF / 2
    elif name.startswith("flick_dose_T"):
        t = int(name.rsplit("T", 1)[1])
        ax[((g - 1) // t) % 2 == 0, 0] = 2 * A_SELF
    elif name.startswith("flick_peak_T"):
        t = int(name.rsplit("T", 1)[1])
        ax[((g - 1) // t) % 2 == 0, 0] = A_SELF
    elif name.startswith("tictac_T"):
        t = int(name.rsplit("T", 1)[1])
        tic = ((g - 1) // t) % 2 == 0
        ax[tic, 0] = A_SELF
        ax[~tic, 1] = A_SELF
    elif name.startswith("impulse_P"):
        p = int(name.rsplit("P", 1)[1])
        ax[g % p == 0, 0] = A_SELF * p
    elif name.startswith("shuffled_flick_T"):
        t = int(name.rsplit("T", 1)[1])
        ax[((g - 1) // t) % 2 == 0, 2] = 2 * A_SELF
    else:
        raise ValueError(f"unknown arm {name}")
    return ax


ARMS = (
    ["steady", "flipped_only", "steady_mixed"]
    + [f"flick_dose_T{t}" for t in FLICK_TS]
    + [f"flick_peak_T{t}" for t in FLICK_TS]
    + [f"tictac_T{t}" for t in TICTAC_TS]
    + [f"impulse_P{p}" for p in IMPULSE_PS]
    + [f"shuffled_flick_T{t}" for t in SHUFFLED_TS]
)


def _relax_stacked(theta, ax_h, ax_o, ax_s, sign_h, sign_o, sign_s):
    """gf.relax with three reference pulls. References are
    binary patterns (angles 0/pi), so sin(theta - ref) equals
    sign * sin(theta) with sign = 1 - 2*bit; ax_* are (rows, 1)
    per-specimen coefficients, sign_* broadcastable. Neighbour
    sums replace the dense adjacency matmul. Algebraically
    identical to gf.relax (floating-point agreement ~1e-15);
    steady arm replicates selfknow combined_healthy to within
    decode-boundary rounding (tested)."""
    th = theta.copy()
    for _ in range(gf.STEPS):
        s, c = np.sin(th), np.cos(th)
        coup = gf.KAPPA * (c * s[:, gf.ADJ].sum(axis=2)
                           - s * c[:, gf.ADJ].sum(axis=2))
        force = (coup - gf.A_PIN * 2 * s * c
                 - s * (ax_h * sign_h + ax_o * sign_o
                        + ax_s * sign_s))
        th = th + gf.DT * force
    return th % (2 * np.pi)


def run_arms(seed, pop=256, gens=200, arms=None):
    """Paired-lineage run of rhythm arms under common random
    numbers (same RNG layout as selfknow.run_arms).

    Returns dict arm -> metrics: per-specimen CI/components at
    generations 10/50/100/200 (as available), per-specimen CI
    averaged over generations 85-100 (phase-averaged endpoint),
    mean drift gens 51-100, per-specimen stress viability at
    g100 (stress copy WITHOUT pinning)."""
    rng = np.random.default_rng(seed)
    founder = gf.founder_pattern()
    trauma = gf.trauma_pattern()
    shuffled_ref = rng.permutation(founder)
    copy_noise = rng.normal(0, gf.SIGMA_COPY, (gens, pop, N))
    flip_hit = rng.random((gens, pop))
    flip_pick = rng.random((gens, pop))
    stress_noise = rng.normal(0, gf.SIGMA_STRESS,
                               (STRESS_REPS, pop, N))

    names = list(arms) if arms else list(ARMS)
    n_arms = len(names)
    sched = np.stack([schedule(nm, gens) for nm in names])  # A,G,3
    checkpoints = [g for g in (10, 50, 100, 200) if g <= gens]

    bits = np.tile(trauma, (n_arms * pop, 1))
    sign_h = 1 - 2 * founder
    sign_s = 1 - 2 * shuffled_ref
    snaps = {nm: {} for nm in names}
    drift_sum = np.zeros(n_arms)
    drift_n = 0
    ci_tail_sum = np.zeros((n_arms, pop))
    ci_tail_n = 0
    stress_via = None

    for g in range(1, gens + 1):
        prev = bits
        ax = np.repeat(sched[:, g - 1, :], pop, axis=0)  # rows,3
        raw = (prev * np.pi
               + np.tile(copy_noise[g - 1], (n_arms, 1))) % (2 * np.pi)
        bits = gf.decode(_relax_stacked(
            raw, ax[:, [0]], ax[:, [1]], ax[:, [2]],
            sign_h, 1 - 2 * prev, sign_s))
        # Targeted flips, shared hit/pick streams across arms.
        hit = flip_hit[g - 1] < MU_FLIP
        if hit.any():
            same = (bits[:, gf.ADJ] == bits[:, :, None]).sum(axis=2)
            for a in range(n_arms):
                base = a * pop
                for i in np.where(hit)[0]:
                    weak_sites = np.where(same[base + i] <= 1)[0]
                    if len(weak_sites):
                        pick = int(flip_pick[g - 1, i]
                                   * len(weak_sites))
                        bits[base + i, weak_sites[pick]] ^= 1
        if 51 <= g <= 100:
            drift_sum += np.mean(
                (bits != prev).reshape(n_arms, pop, N), axis=(1, 2))
            drift_n += 1
        if 85 <= g <= 100:
            ci_all, _, _, _ = sk.crystallization(bits, founder)
            ci_tail_sum += ci_all.reshape(n_arms, pop)
            ci_tail_n += 1
        if g in checkpoints:
            ci, fid, weak, walls = sk.crystallization(bits, founder)
            for a, nm in enumerate(names):
                sl = slice(a * pop, (a + 1) * pop)
                snaps[nm][g] = {
                    "ci": ci[sl], "fidelity": fid[sl],
                    "weak": weak[sl], "walls": walls[sl],
                    "flipped_fraction": float(np.mean(
                        weak[sl] <= gf.FLIPPED_WEAK_MAX)),
                    "patch_retention": float(np.mean(
                        bits[sl][:, gf.PATCH] == trauma[gf.PATCH])),
                }
        if g == 100:
            via = np.zeros((n_arms, pop))
            for r in range(STRESS_REPS):
                raw = (bits * np.pi + np.tile(
                    stress_noise[r], (n_arms, 1))) % (2 * np.pi)
                child = gf.decode(_relax_stacked(
                    raw, 0.0, 0.0, 0.0, sign_h, 1 - 2 * bits,
                    sign_s))
                via += gf.viability(child, bits).reshape(n_arms, pop)
            stress_via = via / STRESS_REPS

    out = {}
    for a, nm in enumerate(names):
        out[nm] = {
            "snapshots": snaps[nm],
            "ci_mean_85_100": (ci_tail_sum[a] / ci_tail_n
                               if ci_tail_n else None),
            "drift_51_100": (float(drift_sum[a] / drift_n)
                             if drift_n else None),
            "stress_viability_g100": (stress_via[a]
                                      if stress_via is not None
                                      else None),
        }
    return out
