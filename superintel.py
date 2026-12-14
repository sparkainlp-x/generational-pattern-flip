# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Generational pattern flip v0.5.0: linked traumas, eureka
jumps, rank dynamics, rewards + competition in self-knowing.

Jean's idea (2026-12-14): "Does an super intelligence
membrane can create multiple link traumas for higher
crystallize output eureka moments and higher self-knowing
performance rank achievements. Also explore rewards +
competition efficiency system in self-knowing"

Mapping (metaphors only): the "super intelligence membrane"
is the v0.2.0 combined system (targeted weak-site flips +
self-knowing pinning toward the healthy/founder reference at
a_self = 0.15). "Multiple linked traumas" are ancestral
shocks stamping multiple checkerboard weak clusters, linked
(clusters adjacent, min graph distance 1) vs unlinked
(distance >= 2), matched total weak count 6. "Eureka
moments" are sudden per-lineage crystallization-index jumps.
"Performance rank" is lineage rank in the pooled population.
"Rewards + competition" is tournament selection (fixed
population, offspring replace losers) with self-knowing dose
allocated uniformly, reward-proportionally (more dose to
higher CI), or need-based (more dose to weaker specimens),
at matched total dose.

Classical toy only. NO claims about real trauma,
intelligence, consciousness, or psychology.
"""

import numpy as np

import genflip as gf
import selfknow as sk

N = gf.N
MU_FLIP = gf.MU_FLIP
A_SELF = 0.15
EUREKA_1GEN = 0.05     # frozen: 1-generation CI gain
EUREKA_5GEN = 0.08     # frozen: 5-generation CI gain
SELECT_EVERY = 10      # tournament / dose reallocation period
DOSE_CAP = 0.60        # per-specimen pinning cap (v0.4.0 range)


def _stamp(specs):
    bits = gf.founder_pattern()
    for qs, rs in specs:
        for q in qs:
            for r in rs:
                bits[q * gf.LR + r] = (q + r) % 2
    return bits


# All trauma geometries matched at weak count 6 (the v0.1.0
# single-cluster value). Hamming distance to founder and wall
# count differ slightly; disclosed in prereg/results.
GEOMETRIES = {
    "no_shock": gf.founder_pattern(),
    "single": gf.trauma_pattern(),
    "linked2": _stamp([((1, 2), range(0, 4)),
                       ((3, 4), range(4, 8))]),
    "unlinked2": _stamp([((1, 2), range(0, 4)),
                         ((4, 5), range(4, 8))]),
    "linked3": _stamp([((0, 1), range(1, 3)),
                       ((0, 1), range(3, 5)),
                       ((4, 5), range(0, 2))]),
    "unlinked3": _stamp([((0, 1), range(1, 4)),
                         ((0, 1), range(5, 8)),
                         ((3, 4), range(1, 4))]),
}

# Block A arm: (geometry, treatment)
# treatment: combined / flipped / none
BLOCK_A = [(geo, tr) for geo in
           ("single", "linked2", "unlinked2", "linked3",
            "unlinked3", "no_shock")
           for tr in ("combined", "flipped", "none")]

# Block B arm: (selection, allocation, reference)
# selection: independent / tournament
# allocation: uniform / reward / need
BLOCK_B = [(sel, alloc, "healthy")
           for sel in ("independent", "tournament")
           for alloc in ("uniform", "reward", "need")] + \
          [("tournament", "uniform", "shuffled")]


def _relax_rows(theta, ax_row, sign_ref):
    th = theta.copy()
    for _ in range(gf.STEPS):
        s, c = np.sin(th), np.cos(th)
        coup = gf.KAPPA * (c * s[:, gf.ADJ].sum(axis=2)
                           - s * c[:, gf.ADJ].sum(axis=2))
        force = coup - gf.A_PIN * 2 * s * c - ax_row * s * sign_ref
        th = th + gf.DT * force
    return th % (2 * np.pi)


def _allocate(ci, weak, alloc):
    """Per-specimen pinning dose, mean exactly A_SELF
    (cap applied then renormalized once; mean restored)."""
    if alloc == "uniform":
        return np.full(len(ci), A_SELF)
    if alloc == "reward":
        w = np.exp(4.0 * (ci - ci.mean()))
    elif alloc == "need":
        w = 1.0 + weak
    else:
        raise ValueError(alloc)
    dose = A_SELF * w / w.mean()
    dose = np.minimum(dose, DOSE_CAP)
    dose = dose * (A_SELF / dose.mean())
    return np.minimum(dose, DOSE_CAP)


def _run_stacked(seed, arm_defs, pop, gens):
    """arm_defs: list of dicts with start pattern, flips bool,
    reference sign vector or None, selection, allocation.
    Common random numbers across arms. Returns per-arm CI and
    weak trajectories (pop, gens+1 incl. g0), final bits,
    mean dose actually delivered, diversity at checkpoints."""
    rng = np.random.default_rng(seed)
    founder = gf.founder_pattern()
    copy_noise = rng.normal(0, gf.SIGMA_COPY, (gens, pop, N))
    flip_hit = rng.random((gens, pop))
    flip_pick = rng.random((gens, pop))
    # Tournament parent draws, shared across arms.
    n_events = gens // SELECT_EVERY
    tourney = rng.integers(0, pop, (n_events, pop, 2))

    n_arms = len(arm_defs)
    bits = np.stack([np.tile(d["start"], (pop, 1))
                     for d in arm_defs]).reshape(n_arms * pop, N)
    sign_ref = np.zeros((n_arms * pop, N))
    for a, d in enumerate(arm_defs):
        if d["ref_sign"] is not None:
            sign_ref[a * pop:(a + 1) * pop] = d["ref_sign"]
    dose = np.zeros((n_arms, pop))
    for a, d in enumerate(arm_defs):
        if d["ref_sign"] is not None:
            dose[a] = A_SELF
    dose_total = np.zeros(n_arms)

    ci_traj = np.zeros((n_arms, pop, gens + 1))
    weak_traj = np.zeros((n_arms, pop, gens + 1))
    ci, _, weak, _ = sk.crystallization(bits, founder)
    ci_traj[:, :, 0] = ci.reshape(n_arms, pop)
    weak_traj[:, :, 0] = weak.reshape(n_arms, pop)

    event = 0
    for g in range(1, gens + 1):
        ax_row = dose.reshape(n_arms * pop, 1)
        dose_total += dose.mean(axis=1)
        noise = np.tile(copy_noise[g - 1], (n_arms, 1))
        raw = (bits * np.pi + noise) % (2 * np.pi)
        bits = gf.decode(_relax_rows(raw, ax_row, sign_ref))
        # Targeted weak-site flips (arms with flips=True).
        hit = flip_hit[g - 1] < MU_FLIP
        if hit.any():
            same = (bits[:, gf.ADJ]
                    == bits[:, :, None]).sum(axis=2)
            for a, d in enumerate(arm_defs):
                if not d["flips"]:
                    continue
                base = a * pop
                for i in np.where(hit)[0]:
                    weak_sites = np.where(same[base + i] <= 1)[0]
                    if len(weak_sites):
                        pick = int(flip_pick[g - 1, i]
                                   * len(weak_sites))
                        bits[base + i, weak_sites[pick]] ^= 1
        ci, _, weak, _ = sk.crystallization(bits, founder)
        ci = ci.reshape(n_arms, pop)
        weak = weak.reshape(n_arms, pop)
        ci_traj[:, :, g] = ci
        weak_traj[:, :, g] = weak
        if g % SELECT_EVERY == 0 and g < gens:
            for a, d in enumerate(arm_defs):
                sl = slice(a * pop, (a + 1) * pop)
                if d["selection"] == "tournament":
                    p1, p2 = tourney[event, :, 0], tourney[event, :, 1]
                    win = np.where(ci[a, p1] >= ci[a, p2], p1, p2)
                    bits[sl] = bits[sl][win]
                    ci[a] = ci[a][win]
                    weak[a] = weak[a][win]
                    # Trajectory records pre-selection state at g;
                    # selection acts on the breeding population.
                if d["ref_sign"] is not None:
                    dose[a] = _allocate(ci[a], weak[a],
                                        d["allocation"])
            event += 1

    out = []
    for a, d in enumerate(arm_defs):
        final = bits[a * pop:(a + 1) * pop]
        # Diversity: mean pairwise Hamming on a fixed subsample.
        sub = final[::max(1, pop // 32)][:32]
        ham = np.mean(sub[:, None, :] != sub[None, :, :])
        out.append({
            "ci_traj": ci_traj[a], "weak_traj": weak_traj[a],
            "final_bits": final,
            "mean_dose_total": float(dose_total[a]),
            "diversity_final": float(ham),
        })
    return out


def run_block_a(seed, pop=192, gens=200):
    founder = gf.founder_pattern()
    defs = []
    for geo, tr in BLOCK_A:
        defs.append({
            "start": GEOMETRIES[geo],
            "flips": tr in ("combined", "flipped"),
            "ref_sign": (1 - 2 * founder) if tr == "combined"
                        else None,
            "selection": "independent", "allocation": "uniform",
        })
    results = _run_stacked(seed, defs, pop, gens)
    return {f"{geo}__{tr}": r
            for (geo, tr), r in zip(BLOCK_A, results)}


def run_block_b(seed, pop=256, gens=200):
    founder = gf.founder_pattern()
    rng = np.random.default_rng(seed + 777)
    shuffled = rng.permutation(founder)
    defs = []
    for sel, alloc, ref in BLOCK_B:
        defs.append({
            "start": GEOMETRIES["linked2"],
            "flips": True,
            "ref_sign": 1 - 2 * (founder if ref == "healthy"
                                 else shuffled),
            "selection": sel, "allocation": alloc,
        })
    results = _run_stacked(seed, defs, pop, gens)
    return {f"{sel}__{alloc}__{ref}": r
            for (sel, alloc, ref), r in zip(BLOCK_B, results)}


def eureka_stats(ci_traj, weak_traj):
    """Eureka = 1-gen CI gain >= EUREKA_1GEN (primary) and
    5-gen gain >= EUREKA_5GEN. Per-lineage counts, mean size,
    median timing, mean weak count just before the jump."""
    d1 = np.diff(ci_traj, axis=1)
    ev = d1 >= EUREKA_1GEN
    counts = ev.sum(axis=1)
    sizes = d1[ev]
    gens_idx = np.where(ev)[1] + 1
    weak_before = weak_traj[:, :-1][ev]
    d5 = ci_traj[:, 5:] - ci_traj[:, :-5]
    ev5 = d5 >= EUREKA_5GEN
    return {
        "rate_per_lineage": float(counts.mean()),
        "frac_lineages_any": float(np.mean(counts > 0)),
        "mean_size": float(sizes.mean()) if len(sizes) else None,
        "median_gen": float(np.median(gens_idx))
                      if len(gens_idx) else None,
        "mean_weak_before": float(weak_before.mean())
                            if len(weak_before) else None,
        "rate5_per_lineage": float(ev5.sum(axis=1).mean()),
        "counts": counts,
    }
