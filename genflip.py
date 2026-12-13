# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Generational pattern flip v0.1.0: ancestral weak-cluster
inheritance, flipping mechanisms, and collective synergy in a
classical Kuramoto toy.

Jean's brief (2026-12-13): "explore possibilities of miles of
years in human history for creating various patterns ( ex
generations traumas) for output of a new specimens flipping
the traumas pattern and have higher synergy collective
evolution influence"

Mapping (metaphors only): a specimen is a binary pattern on a
48-cell honeycomb torus of phase oscillators (DNA fecundity
membrane mechanics, reimplemented self-contained); a weak
site has <= 1 same-bit neighbour (the v0.15.0/v0.16.0
weak-site law: weak-site count causally governs copying
survival); generations are lineage copying (child = parent +
copy noise, relaxed, decoded); an ancestral "trauma" is a
checkerboard patch stamped into the founder, creating a
clustered set of weak sites descendants inherit; "flipping"
is a specimen reaching weak count <= 1; "synergy" is flipped
specimens raising group outcomes under shared stress and/or
growing in frequency under periodic stress.

Classical toy only. NO claims about real trauma, genetics,
epigenetics, psychology, or human evolution.
"""

import numpy as np

LQ, LR, N = 6, 8, 48
KAPPA = 0.10
A_PIN = 1.0
DT = 0.1
STEPS = 100          # tau = a * t = 10; dt=0.1 decode-identical
                     # to dt=0.05/200 steps on pilot check
SIGMA_COPY = 0.5
SIGMA_STRESS = 1.0
VIABLE = 0.90
FLIPPED_WEAK_MAX = 1
MU_FLIP = 0.02       # spontaneous flip-event rate / specimen / gen
AX_MAJORITY = 0.3    # majority-repair target pull
G_COUPLING = 0.3     # group-stress mean-field coupling
GROUP_SIZE = 16


def hex_adjacency(lq=LQ, lr=LR):
    adj = np.zeros((lq * lr, 6), dtype=int)
    for q in range(lq):
        for r in range(lr):
            i = q * lr + r
            nb = [((q + 1) % lq, r), ((q - 1) % lq, r),
                  (q, (r + 1) % lr), (q, (r - 1) % lr),
                  ((q + 1) % lq, (r - 1) % lr),
                  ((q - 1) % lq, (r + 1) % lr)]
            adj[i] = [qq * lr + rr for qq, rr in nb]
    return adj


ADJ = hex_adjacency()
MAT = np.zeros((N, N))
for _i in range(N):
    MAT[_i, ADJ[_i]] = 1.0

PATCH = [q * LR + r for q in (1, 2) for r in range(7)]


def founder_pattern():
    """Blocky stripe founder: q < 3 -> 0, else 1. Weak count 0."""
    return np.array([0 if (i // LR) < 3 else 1 for i in range(N)])


def trauma_pattern():
    """Founder + ancestral shock: checkerboard patch q in {1,2},
    r in 0..6 stamped over the stripe. Weak count 6, clustered."""
    bits = founder_pattern()
    for q in (1, 2):
        for r in range(7):
            bits[q * LR + r] = (q + r) % 2
    return bits


def _graph_distance(a, b):
    seen = {a: 0}
    frontier = [a]
    while frontier:
        nxt = []
        for x in frontier:
            if x == b:
                return seen[x]
            for y in ADJ[x]:
                if y not in seen:
                    seen[y] = seen[x] + 1
                    nxt.append(int(y))
        frontier = nxt
    return 99


def scattered_pattern(target_weak=6):
    """Matched-count control: greedy isolated flips (graph
    distance >= 2 apart) until weak count matches the trauma
    cluster. Deterministic; same weak count, unclustered."""
    cur = founder_pattern()
    chosen = []
    while weak_counts(cur[None, :])[0] < target_weak:
        best = None
        for i in range(N):
            if i in chosen:
                continue
            if any(_graph_distance(i, c) < 2 for c in chosen):
                continue
            trial = cur.copy()
            trial[i] ^= 1
            w = int(weak_counts(trial[None, :])[0])
            if best is None or w > best[0]:
                best = (w, i)
        if best is None:
            break
        chosen.append(best[1])
        cur[best[1]] ^= 1
    return cur, chosen


def weak_counts(bits):
    """Per-specimen count of sites with <= 1 same-bit neighbour."""
    same = (bits[:, ADJ] == bits[:, :, None]).sum(axis=2)
    return (same <= 1).sum(axis=1)


def relax(theta, kappa=KAPPA, target=None, ax=0.0):
    """Double-well pinning + neighbour coupling (adjacency-matrix
    identity, same equations as sibling packages). Optional
    target pull -ax*sin(theta - target)."""
    th = theta.copy()
    for _ in range(STEPS):
        s, c = np.sin(th), np.cos(th)
        coup = kappa * (c * (s @ MAT.T) - s * (c @ MAT.T))
        force = coup - A_PIN * 2 * s * c
        if target is not None and ax != 0.0:
            force = force - ax * np.sin(th - target)
        th = th + DT * force
    return th % (2 * np.pi)


def decode(theta):
    d0 = np.minimum(theta, 2 * np.pi - theta)
    d1 = np.abs(theta - np.pi)
    return (d1 < d0).astype(int)


def copy_gen(bits, sigma, rng, target=None, ax=0.0):
    raw = (bits * np.pi + rng.normal(0, sigma, bits.shape)) % (2 * np.pi)
    return decode(relax(raw, target=target, ax=ax))


def viability(child, parent):
    return np.mean(child == parent, axis=1) >= VIABLE


def run_inheritance(rng, pop=256, gens=300):
    """Neutral lineage copying from founder / trauma / scattered
    starts. Returns weak-count trajectories and patch retention."""
    starts = {"founder": founder_pattern(),
              "trauma": trauma_pattern(),
              "scattered": scattered_pattern()[0]}
    trauma = starts["trauma"]
    out = {}
    for name, start in starts.items():
        bits = np.tile(start, (pop, 1))
        weak_traj, patch_traj = [], []
        for _ in range(gens):
            bits = copy_gen(bits, SIGMA_COPY, rng)
            weak_traj.append(float(weak_counts(bits).mean()))
            patch_traj.append(
                float(np.mean(bits[:, PATCH] == trauma[PATCH])))
        out[name] = {"weak": weak_traj, "patch_retention": patch_traj}
    return out


def excess_half_life(traj, control_traj):
    """First generation where excess over control falls to half
    its generation-1 value (linear interpolation)."""
    excess = np.array(traj) - np.array(control_traj)
    half = excess[0] / 2.0
    for g in range(1, len(excess)):
        if excess[g] <= half:
            t = (excess[g - 1] - half) / (excess[g - 1] - excess[g])
            return float(g + t)
    return float("nan")


def run_mechanisms(rng, pop=256, gens=200):
    """Flipping emergence from an all-trauma population under
    five arms: none / targeted weak-site flips / random-site
    flips (matched rate) / recombination / majority repair."""
    trauma = trauma_pattern()
    arms = ["none", "targeted", "random", "recomb", "majority"]
    out = {}
    for arm in arms:
        bits = np.tile(trauma, (pop, 1))
        frac = []
        for _ in range(gens):
            if arm == "recomb":
                partner = bits[rng.permutation(pop)]
                mask = np.zeros((pop, N), dtype=bool)
                mask[:, : N // 2] = True
                bits = copy_gen(np.where(mask, bits, partner),
                                SIGMA_COPY, rng)
            elif arm == "majority":
                majority = (bits.mean(axis=0) >= 0.5).astype(int)
                bits = copy_gen(bits, SIGMA_COPY, rng,
                                target=majority * np.pi, ax=AX_MAJORITY)
            else:
                bits = copy_gen(bits, SIGMA_COPY, rng)
                if arm in ("targeted", "random"):
                    hit = rng.random(pop) < MU_FLIP
                    same = (bits[:, ADJ] == bits[:, :, None]).sum(axis=2)
                    for i in np.where(hit)[0]:
                        if arm == "targeted":
                            weak_sites = np.where(same[i] <= 1)[0]
                            if len(weak_sites):
                                bits[i, rng.choice(weak_sites)] ^= 1
                        else:
                            bits[i, rng.integers(N)] ^= 1
            frac.append(float(np.mean(
                weak_counts(bits) <= FLIPPED_WEAK_MAX)))
        out[arm] = frac
    return out


def run_stress_single(rng, trials=1024):
    """Single-specimen stress viability (sigma_stress copy) for
    founder / trauma / scattered / shuffled-trauma patterns."""
    trauma = trauma_pattern()
    shuffled = rng.permutation(trauma)
    starts = {"founder": founder_pattern(), "trauma": trauma,
              "scattered": scattered_pattern()[0],
              "shuffled": shuffled}
    out = {}
    for name, start in starts.items():
        bits = np.tile(start, (trials, 1))
        child = copy_gen(bits, SIGMA_STRESS, rng)
        out[name] = float(np.mean(viability(child, bits)))
    return out


def group_stress_batch(members, rng, g_coup=G_COUPLING):
    """Shared stress episode: members (groups, G, N) copy under
    stress noise while coupled to their group's circular mean
    phase per site. Returns viability (groups, G)."""
    raw = (members * np.pi
           + rng.normal(0, SIGMA_STRESS, members.shape)) % (2 * np.pi)
    th = raw.copy()
    for _ in range(STEPS):
        s, c = np.sin(th), np.cos(th)
        coup = KAPPA * (c * (s @ MAT.T) - s * (c @ MAT.T))
        ms = s.mean(axis=1, keepdims=True)
        mc = c.mean(axis=1, keepdims=True)
        force = coup - A_PIN * 2 * s * c - g_coup * (s * mc - c * ms)
        th = th + DT * force
    dec = decode(th % (2 * np.pi))
    return np.mean(dec == members, axis=2) >= VIABLE


def run_group_synergy(rng, groups=300):
    """Groups of 16 trauma specimens with 0/2/4/8/16 flipped
    (founder-pattern) members under shared stress."""
    trauma, founder = trauma_pattern(), founder_pattern()
    out = {}
    for n_flip in (0, 2, 4, 8, 16):
        members = np.tile(trauma, (groups, GROUP_SIZE, 1)).astype(float)
        members[:, :n_flip] = founder
        via = group_stress_batch(members, rng)
        entry = {"group_viability": float(via.mean())}
        if n_flip < GROUP_SIZE:
            entry["unflipped_member_viability"] = float(
                via[:, n_flip:].mean())
        if n_flip > 0:
            entry["flipped_member_viability"] = float(
                via[:, :n_flip].mean())
        out[str(n_flip)] = entry
    return out


def run_selection(rng, pop=512, gens=200, stress_every=10):
    """Flipped-minority frequency trajectory: 25% founder-pattern
    (flipped) specimens in a trauma population, lineage-tagged.
    Stress arm resamples from stress-viable survivors every
    `stress_every` generations; control copies neutrally."""
    trauma, founder = trauma_pattern(), founder_pattern()
    out = {}
    for arm in ("stress", "control"):
        bits = np.tile(trauma, (pop, 1))
        bits[: pop // 4] = founder
        tag = np.zeros(pop, dtype=bool)
        tag[: pop // 4] = True
        frac = []
        for g in range(1, gens + 1):
            if arm == "stress" and g % stress_every == 0:
                child = copy_gen(bits, SIGMA_STRESS, rng)
                via = viability(child, bits)
                if via.sum() >= 10:
                    idx = rng.choice(np.where(via)[0], size=pop,
                                      replace=True)
                    bits, tag = child[idx], tag[idx]
                else:
                    bits = child
            else:
                bits = copy_gen(bits, SIGMA_COPY, rng)
            frac.append(float(tag.mean()))
        out[arm] = frac
    return out
