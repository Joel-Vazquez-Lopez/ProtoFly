"""Small randomized-run invariants, independent of Brian2 and FlyGym."""
from importlib import import_module

import numpy as np
import pandas as pd

schedule = import_module("49zzp_schedule")
report = import_module("49zzp_report")


def test_locked_randomization():
    manifest = schedule.load()
    assert manifest.groupby("history").switch.first().tolist() == [10, 8, 9, 7]
    assert len(manifest) == manifest.seed.nunique() == 46
    assert (manifest.initial == manifest.history%2).all()
    for h, g in manifest.groupby("history"):
        assert g.episode.tolist() == list(range(1, g.switch.iloc[0]+4))
        for col in ["layout","first"]:
            assert g[col].nunique() == 2


def test_forks_isolate_post_contact_memory(tmp_path, monkeypatch):
    manifest = schedule.load()
    monkeypatch.setattr(schedule, "load", lambda: manifest)
    monkeypatch.chdir(tmp_path)
    (tmp_path/"results").mkdir()

    class Memory:
        trace = np.zeros(1)
        log = []

    memory = Memory()
    events = []

    def trial(seed, layout, first):
        events.append((seed, layout, first))
        memory.log.extend([[0], [1]])
        path = [[0]*13+[1.]]
        return 0, None, [0., 0.], [1, 2], path, None, None, [first, 1-first]

    def outcome(pose, goals, vector, target, omitted):
        reward = target == 0 and not omitted
        memory.trace += 1 if reward else -1
        return 0, 60 if reward else 0

    for block in (0,1):
        schedule.simulate(block, memory, trial, outcome)
        schedule.simulate(block, memory, trial, outcome)
    assert len(events) == 62
    for h in range(4):
        with np.load(f"results/exp49zzp_{h}.npz") as r:
            g = manifest[manifest.history == h]
            start = g.switch.iloc[0]-1
            w = r["traces"][:,0]
            assert w[0] == 0 and w[start] == w[start+4]
            assert abs(w[start+1]-w[start+5]) == 2
            assert len(r["diagnostics"]) == 2*len(w)
            assert r["records"][4,7] == 0
            assert r["records"][start,4] != r["records"][start+4,4]


def test_gate_boundaries():
    base = schedule.load()
    base["offset"] = base.episode-base.switch
    base["arm"] = np.where(base.offset < 0, "prefix", "move")
    df = pd.concat([base, base[base.offset >= 0].assign(arm="stay")], ignore_index=True)
    df["correct"] = (df.arm != "move") | (df.offset != 0)
    df["taste_ok"] = True
    df["up"], df["contact"], df["chosen"] = .8, 0, 0
    assert all(report.metrics(df)[1].values())
    df.loc[(df.arm == "move") & (df.offset == 2) & (df.history < 2), "correct"] = False
    assert all(report.metrics(df)[1].values())
    df.loc[(df.arm == "stay") & (df.offset == 3) & (df.history == 0), "correct"] = False
    _, gates = report.metrics(df)
    assert not gates["late"] and not gates["every_history"] and not gates["both_directions"]
    df.loc[(df.episode == 6) & (df.history < 2), "correct"] = False
    assert not report.metrics(df)[1]["return_after_empty"]


def test_public_randomized_replay():
    df = pd.read_csv("docs/49zzp-results.csv", float_precision="round_trip")
    paths = pd.read_csv("docs/49zzp-traces.csv", float_precision="round_trip")
    model = pd.read_csv("docs/49zzg-cells.csv", float_precision="round_trip")
    with np.load("docs/49zzp-replay.npz") as data:
        scores = data["mbon"] @ model.beta.where(model.side == "right", 0).to_numpy()
        np.testing.assert_allclose(scores, df[["first_score", "second_score"]], rtol=0, atol=1e-7)
        for h in range(4):
            forks = df[(df.history == h) & (df.offset == 0)].index
            assert len(forks) == 2
            for key in ["counts", "side", "mbon"]:
                np.testing.assert_array_equal(data[key][forks[0]], data[key][forks[1]])
    np.testing.assert_array_equal(df.chosen, df["first"] ^ scores.argmax(axis=1))
    for row in df.itertuples():
        path = paths[(paths.history == row.history) & (paths.trial == row.trial)]
        report.audit_path(path, row)
    pairs, gates = report.metrics(df)
    pd.testing.assert_frame_equal(pairs.rename_axis(columns=None), pd.read_csv("docs/49zzp-pairs.csv"))
    assert not gates["return_after_empty"]


def test_error_partition():
    module = import_module("49zzq_errors")
    frame = pd.read_csv("docs/49zzq-errors.csv", float_precision="round_trip")
    with np.load("docs/49zzp-replay.npz") as data:
        strength = np.load("docs/49zzj-49zzl.npz")["strength"]
        found = module.margins(frame, data["counts"], data["side"], data["center"], strength)
    np.testing.assert_allclose(frame[module.RULES], found, atol=1e-9)
    np.testing.assert_array_equal(frame.category, module.classify(frame))
    assert len(frame[frame.period != "excluded"]) == 42


def test_repeated_target_margins():
    repeat = import_module("49zzr_repeat")
    df = pd.read_csv("docs/49zzq-errors.csv")
    out = pd.read_csv("docs/49zzr-results.csv")
    assert out.row.tolist() == repeat.select(df)
    assert out.row.is_unique
    model = pd.read_csv("docs/49zzg-cells.csv", float_precision="round_trip")
    mask = model.side.eq("right").to_numpy()
    with np.load("docs/49zzr-counts.npz") as data:
        counts = data["diagnostics"]
    with np.load("docs/49zzp-replay.npz") as data:
        np.testing.assert_array_equal(counts[:,0,:,1:], data["mbon"][out.row])
        np.testing.assert_array_equal(counts[:,0,:,0], data["side"][out.row])
    for i, row in enumerate(out.itertuples()):
        original = df.loc[row.row]
        target = 0 if original["first"] == original.sugar else 1
        diff = counts[i,:,target,1:]-counts[i,:,1-target,1:]
        values = diff[:,mask] @ model.beta.to_numpy()[mask]
        np.testing.assert_allclose(values, [row.original,row.fresh1,row.fresh2], atol=1e-8, rtol=0)
        assert row.averaged == (values.mean() > 0)
        assert row.fresh_hits == (values[1:] > 0).sum()


def test_crossed_margins_and_alignment():
    module = import_module("49zzu_symmetry")
    frame = pd.read_csv("docs/49zzt-cross.csv", float_precision="round_trip")
    target = pd.read_csv("docs/49zzq-errors.csv").loc[frame.row, "sugar"].to_numpy()
    cells = pd.read_csv("docs/49zzg-cells.csv", float_precision="round_trip")
    with np.load("docs/49zzt-counts.npz") as data:
        scores = data["diagnostics"][:,:,1:] @ cells.beta.where(cells.side == "right", 0).to_numpy()
    np.testing.assert_allclose(scores, frame[["first_score", "second_score"]], atol=1e-8, rtol=0)
    idx = target ^ frame["first"].to_numpy()
    picked = scores[np.arange(len(frame)),idx]-scores[np.arange(len(frame)),1-idx]
    np.testing.assert_allclose(picked, frame.margin, atol=1e-8)
    assert len(frame.drop_duplicates(["row","layout","first"])) == len(frame) == 40
    features = frame["row layout first first_score second_score".split()]
    result = module.aligned(features)
    expected = pd.read_csv("docs/49zzu-symmetry.csv", index_col="row")
    np.testing.assert_allclose(result, expected[result.columns], atol=1e-8)
    flipped = features.assign(first=1-features["first"], layout=1-features.layout)
    np.testing.assert_allclose(module.aligned(flipped)["all"], -result["all"], atol=1e-8)


def test_side_calibration_uses_held_out_banks():
    module = import_module("49zzv_side")
    with np.load("docs/49zzv-calibration.npz") as data:
        raw, side, offset = data["scores"], data["side"], data["offset"]
        assert raw.shape == (3,12,2)
        np.testing.assert_allclose(offset, module.fit(raw,side))
        for i in range(3):
            use = np.arange(3) != i
            independent = module.fit(raw[use],side[use])
            np.testing.assert_allclose(data["held"][i], raw[i]-independent[side[i]])
    for tag, key, file in [("49zzp-replay", "side", "results"), ("49zzt-counts", "diagnostics", "cross")]:
        df = pd.read_csv(f"docs/49zzv-{file}.csv")
        with np.load(f"docs/{tag}.npz") as r:
            bits = r[key] if key == "side" else r[key][:,:,0]
        shift = offset[bits[:,0]]-offset[bits[:,1]]
        np.testing.assert_allclose(df.before-df.after, shift*(1-2*(df["first"] ^ df.sugar)), atol=1e-8)
