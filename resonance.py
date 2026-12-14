# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Generational pattern flip v0.4.0: hunt for resonance.

Jean's ask (2026-12-13): "How to make 8/8 test ok. Explore
all possible for Do all logic for maximum scientific outcomes"

Honest frame: v0.3.0 scored 7/8; the failed claim was C3
resonance (no interior peak; flick CI flat at dwell T1-16,
jump at T32 long dwell) and robustness C2 (the small T1-16
flick gain, +0.009 scored, +0.000 robustness, seed-sensitive).
Bars are NOT moved and v0.3.0 is NOT re-scored. v0.4.0
explores every mechanism that could legitimately produce a
resonance, or explain the long-dwell jump, under new frozen
claims (prereg_v0.4.0.md): duty cycle at long dwell,
amplitude x period surface, finer dwells around the
transition, intrinsic-timescale matching (coupling kappa and
copy noise sigma), lived-reference refresh rhythm, a
4x-population resolution of C2, and rhythm x noise.

Design: six blocks, paired lineages under common random
numbers within each block (same seed across blocks, so noise
streams align where pop/gens match). All arms keep targeted
weak-site flips (mu = 0.02) as in v0.1.0-v0.3.0. Pinning is
toward a reference pattern (healthy founder / shuffled /
lived population-best) with a per-generation amplitude
schedule. Primary readout CI = fidelity_to_founder - weak/48
- walls/144 (v0.2.0/v0.3.0 definition).

Classical toy only. NO claims about real trauma, genetics,
consciousness, or psychology.
"""

import numpy as np

import genflip as gf
import selfknow as sk

N = gf.N
MU_FLIP = gf.MU_FLIP
A_STEADY = 0.15               # v0.2.0/v0.3.0 steady baseline
SURFACE_AMPS = (0.15, 0.30, 0.45, 0.60)   # on-block amplitude
SURFACE_DWELLS = (1, 2, 4, 8, 16, 32)
FINER_DWELLS = (20, 24, 28, 32, 40, 48, 64)
# Cycle-complete horizon per finer dwell: smallest multiple of
# the period (2*dwell) that is >= 192 generations, so total
# dose over the horizon is exact (no finite-horizon imbalance).
FINER_HORIZON = {t: int(np.ceil(192 / (2 * t)) * 2 * t)
                 for t in FINER_DWELLS}
TIMESCALE_SETTINGS = {
    "base": (gf.KAPPA, gf.SIGMA_COPY),        # kappa .10 sigma .50
    "k_lo": (0.05, gf.SIGMA_COPY),
    "k_hi": (0.20, gf.SIGMA_COPY),
    "s_lo": (gf.KAPPA, 0.35),
    "s_hi": (gf.KAPPA, 0.70),
}
TIMESCALE_DWELLS = (1, 4, 16, 32)
LIVED_REFRESH = (1, 4, 16, 64)
C2_DWELLS = (1, 2, 4, 8, 16)

BLOCKS = {
    # name -> (scored pop, gens, checkpoints). Horizons are
    # cycle-complete for the block's periods (exact total dose):
    # duty periods 64/128 -> g128; surface/timescale/lived
    # periods divide 128; finer per-dwell horizons <= 256;
    # c2 primary endpoint is the original v0.3.0 g100.
    "duty": (96, 128, (100, 128)),
    "surface": (80, 128, (100, 128)),
    "finer": (96, 256, (100, 128, 192, 200, 224, 240, 256)),
    "timescale": (80, 128, (100, 128)),
    "lived": (160, 128, (100, 128)),
    "c2": (1024, 100, (100,)),
}


def pulse(gens, on_len, off_len, amp):
    """Amplitude schedule: on_len generations at amp, off_len
    at 0, repeating from generation 1 (starts in on phase)."""
    g = np.arange(gens)
    return np.where(g % (on_len + off_len) < on_len, amp, 0.0)


def _spec(name, sched, ref="healthy", kappa=gf.KAPPA,
          sigma=gf.SIGMA_COPY, refresh=None):
    return {"name": name, "sched": np.asarray(sched, dtype=float),
            "ref": ref, "kappa": kappa, "sigma": sigma,
            "refresh": refresh}


def block_specs(block, gens):
    """Arm specifications for one block at the given horizon."""
    steady = lambda a: np.full(gens, a)
    if block == "duty":
        # Period-64 duty cycle at matched dose (mean 0.15):
        # on-length, off-length and amplitude co-vary by design;
        # the extra controls below separate them.
        return [
            _spec("flipped_only", steady(0.0)),
            _spec("steady015", steady(0.15)),
            _spec("steady030", steady(0.30)),
            _spec("steady060", steady(0.60)),
            _spec("duty25_L16_amp060", pulse(gens, 16, 48, 0.60)),
            _spec("duty50_L32_amp030", pulse(gens, 32, 32, 0.30)),
            _spec("duty75_L48_amp020", pulse(gens, 48, 16, 0.20)),
            # Same amplitude/duty as duty25, double on+off block.
            _spec("on32_duty25_amp060", pulse(gens, 32, 96, 0.60)),
            # One 32-generation season at 0.30, then off forever.
            _spec("block32_then_off",
                  np.where(np.arange(gens) < 32, 0.30, 0.0)),
            _spec("shuffled_duty50", pulse(gens, 32, 32, 0.30),
                  ref="shuffled"),
        ]
    if block == "surface":
        specs = []
        for amp in SURFACE_AMPS:
            specs.append(_spec(f"steady_dose{amp / 2:.3f}",
                               steady(amp / 2)))
            for t in SURFACE_DWELLS:
                specs.append(_spec(
                    f"flick_amp{amp:.2f}_T{t}",
                    pulse(gens, t, t, amp)))
        return specs
    if block == "finer":
        return ([_spec("steady015", steady(A_STEADY))]
                + [_spec(f"flick_T{t}", pulse(gens, t, t, 0.30))
                   for t in FINER_DWELLS])
    if block == "timescale":
        specs = []
        for sname, (kappa, sigma) in TIMESCALE_SETTINGS.items():
            specs.append(_spec(f"{sname}_steady", steady(A_STEADY),
                               kappa=kappa, sigma=sigma))
            for t in TIMESCALE_DWELLS:
                specs.append(_spec(f"{sname}_flick_T{t}",
                                   pulse(gens, t, t, 0.30),
                                   kappa=kappa, sigma=sigma))
        return specs
    if block == "lived":
        specs = [
            _spec("flipped_only", steady(0.0)),
            _spec("fixed_founder", steady(A_STEADY)),
            _spec("steady_shuffled", steady(A_STEADY),
                  ref="shuffled"),
            _spec("lived_never", steady(A_STEADY), ref="lived",
                  refresh=None),
        ]
        for t in LIVED_REFRESH:
            specs.append(_spec(f"lived_T{t}", steady(A_STEADY),
                               ref="lived", refresh=t))
        return specs
    if block == "c2":
        return ([_spec("steady015", steady(A_STEADY))]
                + [_spec(f"flick_dose_T{t}", pulse(gens, t, t, 0.30))
                   for t in C2_DWELLS])
    raise ValueError(f"unknown block {block}")


def _relax_stacked(theta, kappa_row, ax_row, sign_ref):
    """gf.relax with per-row coupling, pinning amplitude and
    reference sign (sign = 1 - 2*bit, so -ax*sin(theta-ref)
    = -ax*sign*sin(theta) for binary references)."""
    th = theta.copy()
    for _ in range(gf.STEPS):
        s, c = np.sin(th), np.cos(th)
        coup = kappa_row * (c * s[:, gf.ADJ].sum(axis=2)
                            - s * c[:, gf.ADJ].sum(axis=2))
        force = coup - gf.A_PIN * 2 * s * c - ax_row * s * sign_ref
        th = th + gf.DT * force
    return th % (2 * np.pi)


def _best_specimen(bits):
    """Lived reference: population specimen with fewest weak
    sites, ties broken by fewest walls then lowest index.
    Selected WITHOUT founder information."""
    weak = gf.weak_counts(bits)
    walls = sk.wall_counts(bits)
    order = np.lexsort((np.arange(len(bits)), walls, weak))
    return bits[order[0]].copy()


def run_block(args):
    """Run one block: (seed, block, pop, gens) -> dict arm ->
    snapshots / phase-averaged CI / reference diagnostics.
    Top-level and picklable for multiprocessing."""
    seed, block, pop, gens = args
    _, _, checkpoints = BLOCKS[block]
    checkpoints = [g for g in checkpoints if g <= gens]
    windows = sorted({(85, 100)} | {(g - 15, g)
                                     for g in checkpoints
                                     if g >= 128})
    windows = [(a, b) for a, b in windows if b <= gens]

    rng = np.random.default_rng(seed)
    founder = gf.founder_pattern()
    trauma = gf.trauma_pattern()
    shuffled_ref = rng.permutation(founder)
    # Common random numbers: standard-normal copy noise scaled
    # per arm by sigma; flip hit/pick shared across arms.
    copy_z = rng.standard_normal((gens, pop, N))
    flip_hit = rng.random((gens, pop))
    flip_pick = rng.random((gens, pop))

    specs = block_specs(block, gens)
    names = [s["name"] for s in specs]
    n_arms = len(specs)
    sched = np.stack([s["sched"] for s in specs])       # A,G
    kappa_row = np.repeat(
        np.array([s["kappa"] for s in specs]), pop)[:, None]
    sigma_arm = np.array([s["sigma"] for s in specs])

    bits = np.tile(trauma, (n_arms * pop, 1))
    sign_ref = np.zeros((n_arms * pop, N))
    for a, s in enumerate(specs):
        sl = slice(a * pop, (a + 1) * pop)
        if s["ref"] == "healthy":
            sign_ref[sl] = 1 - 2 * founder
        elif s["ref"] == "shuffled":
            sign_ref[sl] = 1 - 2 * shuffled_ref
        elif s["ref"] == "lived":
            # Initial lived reference: population best at g0
            # (every specimen is the trauma pattern).
            sign_ref[sl] = 1 - 2 * _best_specimen(bits[sl])
    ref_diag = {nm: {} for nm in names}

    snaps = {nm: {} for nm in names}
    tail_sum = {b: np.zeros((n_arms, pop)) for _, b in windows}
    tail_n = {b: 0 for _, b in windows}

    for g in range(1, gens + 1):
        # Lived-reference refresh at generations 1+T, 1+2T, ...
        # from the population as it stands before copying.
        for a, s in enumerate(specs):
            if s["ref"] == "lived" and s["refresh"] \
                    and g > 1 and (g - 1) % s["refresh"] == 0:
                sl = slice(a * pop, (a + 1) * pop)
                best = _best_specimen(bits[sl])
                sign_ref[sl] = 1 - 2 * best
                ref_diag[s["name"]][g] = {
                    "ref_fidelity": float(np.mean(best == founder)),
                    "ref_weak": int(gf.weak_counts(best[None])[0]),
                }
        ax_row = np.repeat(sched[:, g - 1], pop)[:, None]
        noise = (sigma_arm[:, None, None]
                 * copy_z[g - 1][None]).reshape(n_arms * pop, N)
        raw = (bits * np.pi + noise) % (2 * np.pi)
        bits = gf.decode(_relax_stacked(raw, kappa_row, ax_row,
                                        sign_ref))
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
        for a0, b0 in windows:
            if a0 <= g <= b0:
                ci_all, _, _, _ = sk.crystallization(bits, founder)
                tail_sum[b0] += ci_all.reshape(n_arms, pop)
                if g == b0:
                    tail_n[b0] = b0 - a0 + 1
        if g in checkpoints:
            ci, fid, weak, walls = sk.crystallization(bits, founder)
            for a, nm in enumerate(names):
                sl = slice(a * pop, (a + 1) * pop)
                snaps[nm][g] = {
                    "ci": ci[sl], "fidelity": fid[sl],
                    "weak": weak[sl], "walls": walls[sl],
                    "flipped_fraction": float(np.mean(
                        weak[sl] <= gf.FLIPPED_WEAK_MAX)),
                }

    out = {}
    for a, nm in enumerate(names):
        out[nm] = {
            "snapshots": snaps[nm],
            "ci_phase_avg": {b: tail_sum[b][a] / tail_n[b]
                             for _, b in windows},
            "ref_diag": ref_diag[nm],
        }
    return out
