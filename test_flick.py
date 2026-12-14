# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Tests for generational-pattern-flip v0.3.0 (flick.py)."""

import numpy as np

import flick
import selfknow as sk


def test_steady_replicates_v020_combined():
    a = flick.run_arms(7, pop=32, gens=100, arms=["steady"])
    b = sk.run_arms(7, pop=32, gens=100, arms=["combined_healthy"])
    assert np.array_equal(a["steady"]["snapshots"][100]["ci"],
                          b["combined_healthy"]["snapshots"][100]["ci"])
    assert np.array_equal(
        a["steady"]["stress_viability_g100"],
        b["combined_healthy"]["stress_viability_g100"])


def test_flipped_only_replicates_v020():
    a = flick.run_arms(7, pop=32, gens=100, arms=["flipped_only"])
    b = sk.run_arms(7, pop=32, gens=100, arms=["flipped_only"])
    assert np.array_equal(a["flipped_only"]["snapshots"][100]["ci"],
                          b["flipped_only"]["snapshots"][100]["ci"])


def test_schedule_dose_matching():
    # Dose-matched flick / tic-tac / impulse average to the
    # steady dose over a whole number of cycles; peak-matched
    # flick averages to half dose.
    for t in flick.FLICK_TS:
        s = flick.schedule(f"flick_dose_T{t}", 40 * t)
        assert abs(s[:, 0].mean() - flick.A_SELF) < 1e-12
        s = flick.schedule(f"flick_peak_T{t}", 40 * t)
        assert abs(s[:, 0].mean() - flick.A_SELF / 2) < 1e-12
    for t in flick.TICTAC_TS:
        s = flick.schedule(f"tictac_T{t}", 40 * t)
        assert abs(s.sum(axis=1).mean() - flick.A_SELF) < 1e-12
        assert abs(s[:, 0].mean() - flick.A_SELF / 2) < 1e-12
        assert abs(s[:, 1].mean() - flick.A_SELF / 2) < 1e-12
    for p in flick.IMPULSE_PS:
        s = flick.schedule(f"impulse_P{p}", 40 * p)
        assert abs(s[:, 0].mean() - flick.A_SELF) < 1e-12
    s = flick.schedule("steady_mixed", 100)
    assert np.allclose(s[:, 0], flick.A_SELF / 2)
    assert np.allclose(s[:, 1], flick.A_SELF / 2)


def test_schedule_alternation():
    s = flick.schedule("tictac_T2", 8)
    assert list(s[:, 0] > 0) == [True, True, False, False,
                                  True, True, False, False]
    assert list(s[:, 1] > 0) == [False, False, True, True,
                                  False, False, True, True]
    s = flick.schedule("impulse_P4", 8)
    assert list(s[:, 0] > 0) == [False, False, False, True,
                                  False, False, False, True]


def test_run_arms_deterministic_same_seed():
    arms = ["steady", "flick_dose_T4", "tictac_T2"]
    a = flick.run_arms(11, pop=32, gens=100, arms=arms)
    b = flick.run_arms(11, pop=32, gens=100, arms=arms)
    for arm in arms:
        assert np.array_equal(a[arm]["snapshots"][100]["ci"],
                              b[arm]["snapshots"][100]["ci"])
        assert np.array_equal(a[arm]["ci_mean_85_100"],
                              b[arm]["ci_mean_85_100"])


def test_arm_subset_invariance():
    # Common random numbers: an arm's result must not depend on
    # which other arms are run alongside it.
    solo = flick.run_arms(11, pop=32, gens=100,
                          arms=["flick_dose_T4"])
    group = flick.run_arms(11, pop=32, gens=100,
                           arms=["steady", "flick_dose_T4",
                                 "tictac_T2"])
    assert np.array_equal(
        solo["flick_dose_T4"]["snapshots"][100]["ci"],
        group["flick_dose_T4"]["snapshots"][100]["ci"])
