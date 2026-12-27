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


@pytest.mark.parametrize("experiment", ["49zzc", "49zzf", "49zzh", "49zzl"])
def test_published_spike_scores(experiment):
    model = pd.read_csv(screen.LOCK, float_precision="round_trip")
    assert model.root.nunique() == len(model) == 30
    counts = pd.read_csv(f"docs/{experiment}-counts.csv").sort_values(["arm", "episode", "sample_order"])
    control = "49zzc" if experiment == "49zzf" else experiment
    if experiment == "49zzl":
        cells = pd.read_csv("docs/49zzg-cells.csv")
        assert cells.side.eq("right").sum() == 15
        model.loc[~model.root.isin(cells.root[cells.side == "right"]), "beta"] = 0
    records = pd.concat([pd.read_csv(f"docs/{experiment}-results.csv"), pd.read_csv(f"docs/{control}-control.csv")])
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


def test_sensory_calibration():
    residual = import_module("49zzj_residual")
    with np.load("docs/49zzj-fit.npz") as fit:
        weights, intercept = residual.fit(fit["x"], fit["y"])
        np.testing.assert_allclose(weights, fit["weights"], atol=1e-10)
        np.testing.assert_allclose(intercept, fit["intercept"], atol=1e-10)
    df = pd.read_csv("docs/49zzj-margins.csv")
    for tag in ["49zzf", "49zzh"]:
        with np.load(f"docs/49zzj-{tag}.npz") as data:
            x = data["counts"].reshape(24, 2, -1)
        trials = pd.read_csv(f"docs/{tag}-results.csv")
        sign = 1-2*(trials["first"] ^ trials.sugar)
        effect = ((x[:, 0]-x[:, 1]) @ weights)*sign.to_numpy()[:, None]
        g = df[df.tag == tag]
        for j, method in enumerate(residual.NAMES):
            np.testing.assert_allclose(g[method+"_raw"]-g[method+"_adjusted"], effect[:, j], atol=1e-8)


def test_sparse_readers_and_taste_sensitivity():
    cells = pd.read_csv("docs/49zzg-cells.csv")
    trio = import_module("49zzi_sparse").TRIO
    counts = pd.read_csv("docs/49zzh-counts.csv")
    trials = pd.read_csv("docs/49zzh-results.csv")
    margins = pd.read_csv("docs/49zzi-sparse.csv")
    assert set(cells.loc[cells.root.isin(trio), "cell_type"]) == {"MBON07", "MBON02"}
    for i, row in enumerate(trials.itertuples()):
        samples = counts[(counts.arm == row.arm) & (counts.episode == row.episode)]
        total = samples[list(map(str, trio))].sum(axis=1).to_numpy()
        target = row.sugar ^ row.first
        assert margins["sum"][i] == total[1-target]-total[target]
    taste = import_module("49zzk_taste")
    summary = pd.read_csv("docs/49zzk-errors.csv")
    observed = pd.read_csv("docs/49zzk-margins.csv")
    for threshold, field in zip(summary.threshold.unique(), ("old", "new")):
        np.testing.assert_allclose(taste.replay(trials, threshold), observed[field], atol=1e-10)


def test_paired_hemisphere_scores():
    data = pd.read_csv("docs/49zzm-decisions.csv")
    module = import_module("49zzm_decisions")
    model = pd.read_csv("docs/49zzg-cells.csv", float_precision="round_trip")
    assert len(data) == 96
    for tag in ("49zzc", "49zzf", "49zzh", "49zzl"):
        actual = module.audit(tag, model)
        pd.testing.assert_frame_equal(data[data.tag == tag].reset_index(drop=True), actual, atol=1e-10)


def test_uncertain_trace():
    module = import_module("49zzn_uncertain")
    rows = pd.read_csv("docs/49zzn-uncertain.csv")
    assert len(rows) == 72
    for tag in ("49zzf", "49zzh", "49zzl"):
        df = pd.read_csv(f"docs/{tag}-results.csv")
        actual = module.replay(df, tag)
        np.testing.assert_allclose(actual, rows.loc[rows.tag == tag, list(module.RULES)], atol=1e-10)


def test_stay_branches():
    rows = pd.read_csv("docs/49zzo-results.csv")
    counts = pd.read_csv("docs/49zzo-counts.csv")
    visits = pd.read_csv("docs/49zzl-results.csv").set_index(["initial", "episode"])
    cells = pd.read_csv("docs/49zzg-cells.csv", float_precision="round_trip")
    weights = cells.beta.where(cells.side == "right", 0).to_numpy()
    scores = (counts[cells.root.astype(str)].to_numpy() @ weights).reshape(-1, 2)
    assert len(rows) == 9
    np.testing.assert_allclose(scores, rows[["first_score", "second_score"]], atol=1e-7, rtol=0)
    for r in rows.itertuples():
        original = visits.loc[(r.initial, r.episode)]
        assert r.sugar == r.initial and r.switch_sugar != r.initial
        assert r.seed == original.seed and r.switch_contact == original.contact
        assert r.paired == (r.contact == r.sugar and r.switch_contact == r.switch_sugar)
        if r.offset == 0:
            assert r.contact == r.switch_contact
            assert r.first_score == original.first_score and r.second_score == original.second_score
