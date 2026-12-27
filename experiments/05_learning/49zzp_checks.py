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
