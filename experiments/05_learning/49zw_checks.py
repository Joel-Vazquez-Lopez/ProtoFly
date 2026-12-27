"""Accounting and rule properties for 49zw–49zza. No brain simulator required."""
from importlib import import_module
from pathlib import Path

import numpy as np
import pandas as pd

rules = import_module("49zw_omissions")
docs = Path(__file__).resolve().parents[2] / "docs"


def test_isolated_vs_sustained_omission():
    obs = np.array([[9., 0.], [0., 9.]])
    e = rules.eligibility(obs, 0)
    w = np.zeros(2)
    for _ in range(3):
        w = rules.update(w, e, 30)
    assert w[0] > 0
    np.testing.assert_array_equal(w, rules.update(w, e, -1))
    w = rules.update(w, e, 29)
    assert w[0] > 0
    assert rules.update(w, e, 29)[0] < 0
    np.testing.assert_allclose(rules.eligibility(obs, 1), -e)
    np.testing.assert_array_equal(rules.eligibility(np.ones((2, 2)), 1), [0., 0.])


def test_published_synaptic_replay():
    samples = pd.read_csv(docs/"49zx-samples.csv").iloc[:, 2:].to_numpy().reshape(12, 2, 53)
    outcomes = pd.read_csv(docs/"49zx-results.csv")
    report = import_module("49zx_report")
    for _, run in outcomes.groupby("initial"):
        reconstructed = report.replay(samples, run)
        np.testing.assert_allclose(reconstructed, run[["zero","never","weight_norm","error"]], atol=1e-7)
        assert not run.loc[run.episode == 5, "delivered"].any()


def test_side_bias_and_comparison_geometry():
    compare = import_module("49zy_kc").compare
    # Distinct weak identities on top of a strong shared side cue.
    x = np.zeros((2, 10, 2, 2, 4))
    x[:, :, 0, :, 0] = 9
    x[:, :, 1, :, 1] = 9
    x[:, :, :, 0, 2] = 1
    x[:, :, :, 1, 3] = 1
    assert (compare(x) > 0).all()
    assert (compare(x, True) < 0).all()
    centered = x-x.mean(axis=(0, 1, 3), keepdims=True)
    assert (compare(centered, True) > 0).all()


def test_drive_is_bounded_and_matches_direct_edge_computation():
    scale = import_module("49zz_drive").scale
    score = import_module("49zza_report").score
    w = np.array([-.1, .05, 2])
    np.testing.assert_allclose(scale(w), [1., .6, .2])
    x = np.array([[1, 2, 4], [6, 3, 10]])
    edges = np.array([0, 1, 1, 2, 2, 2])
    counts = np.array([1, 4, 2, 1, 2, 4])
    drive = x[:, edges]*counts
    expected = 1-drive @ scale(w)[edges]/drive.sum(1)
    strengths = np.bincount(edges, weights=counts)
    np.testing.assert_allclose(score(x, w, strengths), expected)


def test_common_no_learning_paths():
    control = None
    for name in ("49zw", "49zy-raw", "49zy-global", "49zy-side", "49zz-total", "49zz-fraction"):
        trial = pd.read_csv(docs/f"{name}-trials.csv")
        assert (trial.correct == (trial.contact == trial.intended)).all()
        fixed = trial[trial.arm == "never"].reset_index(drop=True)
        assert len(fixed) == 1800
        if control is not None:
            pd.testing.assert_frame_equal(control, fixed)
        control = fixed


def test_public_kc_replay():
    with np.load(docs/"49zza-replay.npz") as data:
        counts, side, center, strength = [data[k] for k in ("counts", "side", "center", "strength")]
    df = pd.read_csv(docs/"49zza-results.csv")
    assert counts.shape == (2, 12, 2, 5068)
    for block, g in df.groupby("initial"):
        w = np.zeros(5068)
        for t, r in enumerate(g.itertuples()):
            x = counts[block, t]
            inputs = x*strength
            scaled = inputs*(1-.8*np.clip(10*w, 0, 1))
            scores = 1-scaled.sum(1)/inputs.sum(1)
            np.testing.assert_allclose(scores, [r.first_score, r.second_score], rtol=0, atol=1e-7)
            selected = int(scores[1] > scores[0])
            assert r.chosen == r.first ^ selected
            if r.contact >= 0:
                e = rules.eligibility(x-center[side[block,t]], selected)
                w = rules.update(w, e, r.mn9)
