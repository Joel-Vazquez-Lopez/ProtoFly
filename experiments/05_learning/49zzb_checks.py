"""Regression checks using the public spike counts and fitted coefficients."""
from importlib import import_module

import numpy as np
import pandas as pd
import pytest

screen = import_module("49zzb_spikes")
reader = import_module("49zzc_reader")


def test_paired_layout_and_linear_score():
    np.testing.assert_array_equal(screen.pairs(np.array([[2, 3], [4, 5]])), [-3, 1])
    beta = np.arange(30)
    assert reader.score(np.ones(30), beta) == 435
    with pytest.raises(ValueError):
        reader.score(np.zeros(29), beta)


def test_historical_counts():
    df = pd.read_csv("docs/49zzb-screen.csv")
    for name, overall, minimum in zip(screen.MODELS, [78, 76, 78], [18, 17, 19]):
        g = df[df.model == name]
        assert len(g.drop_duplicates(["seed", "layout"])) == 40
        cells = np.stack([r.groupby(g.layout).sum() for r in (g.DM1 > 0, g.DM4 < 0)])
        assert cells.sum() == overall and cells.min() == minimum


@pytest.mark.parametrize("experiment", ["49zzc", "49zzf"])
def test_published_spike_scores(experiment):
    model = pd.read_csv(screen.LOCK, float_precision="round_trip")
    assert model.root.nunique() == len(model) == 30
    counts = pd.read_csv(f"docs/{experiment}-counts.csv").sort_values(["arm", "episode", "sample_order"])
    records = pd.concat([pd.read_csv(f"docs/{experiment}-results.csv"), pd.read_csv("docs/49zzc-control.csv")])
    records = records.sort_values(["arm", "episode"])
    assert len(records) == 36 and len(counts) == 72
    for field in ("arm", "episode"):
        np.testing.assert_array_equal(counts[field], np.repeat(records[field].to_numpy(), 2))
    np.testing.assert_array_equal(counts.sample_order, np.tile([1, 2], 36))
    activity = counts[model.root.astype(str).tolist()].to_numpy()
    scores = (activity @ model.beta.to_numpy()).reshape(-1, 2)
    np.testing.assert_allclose(scores, records[["first_score", "second_score"]], rtol=0, atol=1e-7)
    np.testing.assert_array_equal(records.chosen, records["first"] ^ scores.argmax(axis=1))
    first = activity.reshape(3, 12, 2, 30)[:, 0]
    np.testing.assert_array_equal(first, np.repeat(first[:1], 3, axis=0))


def test_reconstruct_depression():
    trials = pd.read_csv("docs/49zze-transmission.csv")
    with np.load("docs/49zze-replay.npz") as r:
        counts, side, center, strength, edges = (r[key] for key in ("counts", "side", "center", "strength", "edges"))
    assert edges.sum() == 15535
    for i in [0, 1]:
        trace = np.zeros(len(edges))
        for t, row in enumerate(trials[trials.initial == i].itertuples()):
            x = counts[i, t]
            inputs = x*strength
            expected = 1-(inputs @ np.clip(1-8*trace, .2, 1))/inputs.sum(axis=1)
            np.testing.assert_allclose(expected, [row.first_loss, row.second_loss], atol=1e-12)
            assert edges[trace > 0].sum() == row.depressed
            if row.contact >= 0:
                centered = x-center[side[i, t]]
                ix = row.chosen ^ row.first
                contrast = centered[ix]-centered[1-ix]
                trace = .6*trace + (1 if row.mn9 >= 30 else -1)*contrast/max(1., np.linalg.norm(contrast))


def test_side_sums():
    contributions = pd.read_csv("docs/49zzg-contributions.csv")
    cells = pd.read_csv("docs/49zzg-cells.csv")
    assert set(cells.side) == {"left", "right"}
    for tag in ("49zzc", "49zzf"):
        g = contributions[contributions.tag == tag]
        assert len(g) == 11
        avg = g[cells.root.astype(str)].mean().to_numpy()
        np.testing.assert_allclose(avg, cells[tag+"_shift"], atol=1e-12)
