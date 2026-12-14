# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests for resonance.py (v0.4.0). Small pops/horizons only;
scored runs go through run_v040.py."""

import numpy as np

import genflip as gf
import resonance as rz
import selfknow as sk


def test_pulse_schedule_dose_exact_over_cycles():
    sched = rz.pulse(128, 32, 32, 0.30)
    assert sched.mean() == 0.15
    assert rz.pulse(128, 16, 48, 0.60).mean() == 0.15
    assert rz.pulse(128, 48, 16, 0.20).mean() == 0.15
    assert rz.pulse(128, 32, 96, 0.60).mean() == 0.15


def test_block_arm_counts_and_names_unique():
    expected = {"duty": 10, "surface": 28, "finer": 8,
                "timescale": 25, "lived": 8, "c2": 6}
    for block, count in expected.items():
        specs = rz.block_specs(block, rz.BLOCKS[block][1])
        assert len(specs) == count
        assert len({s["name"] for s in specs}) == count


def test_finer_horizons_cycle_complete():
    for t, horizon in rz.FINER_HORIZON.items():
        assert horizon % (2 * t) == 0
        assert 192 <= horizon <= 256
        assert rz.pulse(horizon, t, t, 0.30).mean() == 0.15


def test_best_specimen_uses_no_founder():
    founder = gf.founder_pattern()
    trauma = gf.trauma_pattern()
    bits = np.tile(trauma, (4, 1))
    bits[2] = founder
    assert np.array_equal(rz._best_specimen(bits), founder)
    bits[2] = trauma
    assert np.array_equal(rz._best_specimen(bits), trauma)


def test_steady_replicates_across_blocks():
    # Same seed/pop/gens: surface steady at dose 0.15 and c2
    # steady015 share noise streams and must agree exactly.
    a = rz.run_block((7, "surface", 8, 100))
    b = rz.run_block((7, "c2", 8, 100))
    ci_a = a["steady_dose0.150"]["snapshots"][100]["ci"]
    ci_b = b["steady015"]["snapshots"][100]["ci"]
    assert np.array_equal(ci_a, ci_b)


def test_run_block_deterministic_and_ci_bounds():
    out1 = rz.run_block((11, "lived", 8, 100))
    out2 = rz.run_block((11, "lived", 8, 100))
    for arm in out1:
        ci1 = out1[arm]["snapshots"][100]["ci"]
        ci2 = out2[arm]["snapshots"][100]["ci"]
        assert np.array_equal(ci1, ci2)
        assert np.all(ci1 <= 1.0) and np.all(ci1 >= -1.0)
    # Lived refresh diagnostics recorded for refreshing arms.
    assert out1["lived_T16"]["ref_diag"]
    assert not out1["lived_never"]["ref_diag"]


def test_crystallization_founder():
    founder = gf.founder_pattern()
    ci, fid, weak, _ = sk.crystallization(founder[None], founder)
    assert fid[0] == 1.0 and weak[0] == 0
    assert 0.7 < ci[0] < 0.85
