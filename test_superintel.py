# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests for v0.5.0 superintel module."""

import numpy as np

import genflip as gf
import superintel as si


def test_geometries_matched_weak():
    for geo in ("single", "linked2", "unlinked2",
                "linked3", "unlinked3"):
        assert gf.weak_counts(si.GEOMETRIES[geo][None])[0] == 6
    assert gf.weak_counts(si.GEOMETRIES["no_shock"][None])[0] == 0


def test_allocation_matched_dose():
    rng = np.random.default_rng(0)
    ci = rng.normal(0.5, 0.1, 256)
    weak = rng.integers(0, 8, 256).astype(float)
    for alloc in ("uniform", "reward", "need"):
        dose = si._allocate(ci, weak, alloc)
        assert abs(dose.mean() - si.A_SELF) < 0.01
        assert dose.max() <= si.DOSE_CAP + 1e-9
        assert dose.min() >= 0


def test_allocation_direction():
    ci = np.linspace(0.2, 0.8, 64)
    weak = np.linspace(8, 0, 64)
    reward = si._allocate(ci, weak, "reward")
    need = si._allocate(ci, weak, "need")
    assert reward[-1] > reward[0]      # rich get richer
    assert need[0] > need[-1]          # weak get more


def test_eureka_stats():
    ci = np.zeros((2, 11))
    ci[0, 5:] = 0.06                   # one 1-gen jump of 0.06
    ci[1] = np.linspace(0, 0.1, 11)    # smooth, no jump
    weak = np.full((2, 11), 3.0)
    eu = si.eureka_stats(ci, weak)
    assert eu["counts"][0] == 1 and eu["counts"][1] == 0
    assert eu["rate_per_lineage"] == 0.5
    assert eu["median_gen"] == 5


def test_small_run_deterministic():
    a = si.run_block_a(123, pop=16, gens=30)
    b = si.run_block_a(123, pop=16, gens=30)
    for k in a:
        assert np.array_equal(a[k]["ci_traj"], b[k]["ci_traj"])
    assert a["single__combined"]["ci_traj"].shape == (16, 31)


def test_block_b_dose_matched():
    out = si.run_block_b(123, pop=32, gens=50)
    for r in out.values():
        # mean dose 0.15/gen over 50 gens, cap slack allowed
        assert abs(r["mean_dose_total"] - 7.5) < 0.5
