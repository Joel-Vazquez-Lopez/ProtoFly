"""49zt–v. Check credit assignment and paired histories."""
from importlib import import_module
from pathlib import Path

import numpy as np
import pandas as pd

Memory = import_module("49zt_encounters").Memory


def test_no_observation_update_and_order():
    memory = Memory()
    obs = np.array([[0, 9], [9, 0]])
    first, vector, score = memory.choose(obs)
    assert first == 0 and not score.any() and memory.trace is None
    memory.contact(vector, 30)
    assert memory.choose(obs[::-1])[0] == 1
    memory.contact(vector, 29)
    assert memory.choose(obs[::-1])[0] == 0
    assert memory.choose(obs)[0] == 1


def test_only_last_outcome_and_no_aliasing():
    memory = Memory()
    vector = np.array([0., 1.])
    memory.contact(vector, 80)
    vector[:] = 0
    np.testing.assert_array_equal(memory.trace, [0., 1.])
    memory.contact(np.array([1., 0.]), 0)
    np.testing.assert_array_equal(memory.trace, [-1., 0.])


def test_paired_conditions_and_unchanged_control():
    docs = Path(__file__).resolve().parents[2] / "docs"
    previous = None
    for tag in ("49zt", "49zu"):
        frame = pd.read_csv(docs / (tag+"-trials.csv"))
        assert len(frame) == 720
        assert (frame.sugar == (frame.initial ^ (frame.trial > 6).astype(int))).all()
        assert (frame.loc[frame.contact < 0, "updated"] == 0).all()
        arm = frame[frame.arm == "never"].reset_index(drop=True)
        assert not arm.updated.any()
        assert arm.groupby(["start", "trial"]).chosen.nunique().max() == 1
        if previous is not None:
            pd.testing.assert_frame_equal(previous, arm)
        previous = arm
        before = frame[frame.trial <= 6]
        views = [before[before.arm == name].drop(columns="arm").reset_index(drop=True)
                 for name in ("learn", "freeze")]
        pd.testing.assert_frame_equal(*views)


def test_replay_live_decisions_from_published_counts():
    docs = Path(__file__).resolve().parents[2] / "docs"
    observations = pd.read_csv(docs / "49zv-samples.csv")
    samples = observations.iloc[:, 2:].to_numpy().reshape(8, 2, 53)
    outcomes = pd.read_csv(docs / "49zv-results.csv")
    assert len(outcomes) == 16
    for _, run in outcomes.groupby("initial"):
        memory = Memory()
        for row in run.itertuples():
            index, vector, scores = memory.choose(samples[row.episode-1])
            assert row.chosen == row.first ^ index
            np.testing.assert_allclose(scores, [row.first_score, row.second_score])
            if row.contact >= 0:
                memory.contact(vector, row.mn9)
