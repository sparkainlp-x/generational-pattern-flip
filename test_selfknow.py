# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests for generational-pattern-flip v0.2.0 (selfknow.py)."""

import numpy as np

import genflip as gf
import selfknow as sk


def test_wall_counts_founder_and_trauma():
    founder = gf.founder_pattern()
    trauma = gf.trauma_pattern()
    assert sk.wall_counts(founder[None, :])[0] == 32
    assert sk.wall_counts(trauma[None, :])[0] > 32
    # Checkerboard: axial edges discordant, diagonal edges
    # concordant (triangular lattice) -> 96 of 144 walls.
    q = np.arange(gf.N) // gf.LR
    r = np.arange(gf.N) % gf.LR
    checker = ((q + r) % 2)[None, :]
    assert sk.wall_counts(checker)[0] == 96


def test_crystallization_index_founder():
    founder = gf.founder_pattern()
    ci, fid, weak, walls = sk.crystallization(founder[None, :], founder)
    assert fid[0] == 1.0 and weak[0] == 0 and walls[0] == 32
    assert abs(ci[0] - (1.0 - 32 / sk.EDGES)) < 1e-12
    ci_t, *_ = sk.crystallization(gf.trauma_pattern()[None, :], founder)
    assert ci_t[0] < ci[0]


def test_run_arms_deterministic_same_seed():
    a = sk.run_arms(7, pop=32, gens=10,
                    arms=["trauma_only", "combined_healthy"])
    b = sk.run_arms(7, pop=32, gens=10,
                    arms=["trauma_only", "combined_healthy"])
    for arm in a:
        assert np.array_equal(a[arm]["snapshots"][10]["ci"],
                              b[arm]["snapshots"][10]["ci"])


def test_common_random_numbers_pairing():
    # Identical arm definition under two names must give identical
    # trajectories: noise streams are shared, not per-arm.
    out = sk.run_arms(7, pop=32, gens=10,
                      arms=["trauma_only", "no_shock"])
    # Different starts, so patterns differ; but re-running the
    # same arm alone vs in a group must not change its result.
    solo = sk.run_arms(7, pop=32, gens=10, arms=["trauma_only"])
    assert np.array_equal(out["trauma_only"]["snapshots"][10]["ci"],
                          solo["trauma_only"]["snapshots"][10]["ci"])


def test_own_reference_pinning_reduces_drift():
    out = sk.run_arms(7, pop=64, gens=100,
                      arms=["trauma_only", "self_own"],
                      a_self_primary=0.3)
    assert out["self_own"]["drift_51_100"] < \
        out["trauma_only"]["drift_51_100"]


def test_paired_diff_and_interaction_arithmetic():
    a = np.array([1.0, 2.0, 3.0, 4.0])
    b = np.array([0.5, 1.0, 1.5, 2.0])
    d = sk.paired_diff(a, b)
    assert abs(d["mean"] - 1.25) < 1e-12
    assert d["ci95"][0] < d["mean"] < d["ci95"][1]
    inter = sk.interaction(a, b, b, b)
    assert abs(inter["mean"] - (2.5 - 1.25 - 1.25 + 1.25)) < 1e-12


def test_stress_viability_bounds():
    out = sk.run_arms(7, pop=32, gens=100, arms=["no_shock"])
    via = out["no_shock"]["stress_viability_g100"]
    assert via.shape == (32,)
    assert np.all((via >= 0.0) & (via <= 1.0))
