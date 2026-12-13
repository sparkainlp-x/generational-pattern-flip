# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests for generational-pattern-flip v0.1.0."""

import numpy as np

import genflip as gf


def test_adjacency_degree_six():
    assert gf.ADJ.shape == (48, 6)
    assert np.all(gf.MAT.sum(axis=1) == 6)


def test_founder_weak_zero():
    assert gf.weak_counts(gf.founder_pattern()[None, :])[0] == 0


def test_trauma_weak_six_clustered():
    trauma = gf.trauma_pattern()
    assert gf.weak_counts(trauma[None, :])[0] == 6
    weak_sites = np.where(
        (trauma[gf.ADJ] == trauma[:, None]).sum(axis=1) <= 1)[0]
    assert all(i in gf.PATCH or
               any(gf._graph_distance(int(i), p) == 1 for p in gf.PATCH)
               for i in weak_sites)


def test_scattered_matched_weak_count():
    scattered, sites = gf.scattered_pattern()
    assert gf.weak_counts(scattered[None, :])[0] == 6
    assert len(sites) == 6


def test_copy_deterministic_same_seed():
    bits = np.tile(gf.trauma_pattern(), (32, 1))
    a = gf.copy_gen(bits, 0.5, np.random.default_rng(5))
    b = gf.copy_gen(bits, 0.5, np.random.default_rng(5))
    assert np.array_equal(a, b)


def test_copy_no_noise_identity():
    bits = np.tile(gf.founder_pattern(), (16, 1))
    child = gf.copy_gen(bits, 0.0, np.random.default_rng(5))
    assert np.array_equal(child, bits)


def test_half_life_interpolation():
    traj = [4.0, 3.0, 2.0, 1.0]
    control = [0.0, 0.0, 0.0, 0.0]
    assert gf.excess_half_life(traj, control) == 3.0


def test_group_stress_shape_and_bounds():
    members = np.tile(gf.trauma_pattern(), (4, 16, 1)).astype(float)
    via = gf.group_stress_batch(members, np.random.default_rng(5))
    assert via.shape == (4, 16)
    assert via.dtype == bool


def test_mechanisms_short_run():
    out = gf.run_mechanisms(np.random.default_rng(5), pop=32, gens=5)
    assert set(out) == {"none", "targeted", "random", "recomb",
                        "majority"}
    assert all(len(v) == 5 for v in out.values())
    assert all(0.0 <= x <= 1.0 for v in out.values() for x in v)
