"""Audit the randomized paired experiment and score the locked gates."""
from importlib import import_module

import numpy as np
import pandas as pd

schedule = import_module("49zzp_schedule")
audit_path = import_module("49zv_report").audit_path
RECORD = "episode seed layout first sugar chosen contact mn9 ms up first_score second_score".split()
PATH = "trial episode ms near1 right1 near4 right4 diff1 diff4 direction count walking x y yaw up d1 d4".split()


def audit(h, center, experiment="49zzp", source=schedule):
    manifest = source.load().query("history == @h").reset_index(drop=True)
    split = int(manifest.switch.iloc[0])-1
    expected = pd.concat([manifest, manifest.iloc[split:]], ignore_index=True)
    with np.load(f"results/exp{experiment}_{h}.npz") as r:
        df = pd.DataFrame(r["records"], columns=RECORD)
        paths = pd.DataFrame(r["trajectories"], columns=PATH)
        obs, traces = r["samples"], r["traces"]
        d = r["diagnostics"].reshape(len(df), 2, 31)
    for col in RECORD[:9]:
        df[col] = df[col].astype(int)
    cols = ["episode", "seed", "layout", "first"]
    pd.testing.assert_frame_equal(df[cols], expected[cols])
    df["history"], df["initial"], df["switch"] = h, h%2, split+1
    df["arm"] = ["prefix"]*split+["move"]*4+["stay"]*4
    df["offset"] = df.episode-df.switch
    df["trial"] = np.arange(len(df))
    paths["history"] = h
    paths["trial"] = paths.trial.astype(int)
    assert (df.sugar == ((h%2) ^ (df.arm == "move").astype(int))).all()
    assert obs.shape == (len(df), 2, 5068) and traces.shape == (len(df), 5068)
    cells = pd.read_csv("docs/49zzg-cells.csv", float_precision="round_trip")
    beta = cells.beta.where(cells.side == "right", 0).to_numpy()
    scores = d[:, :, 1:] @ beta
    np.testing.assert_allclose(scores, df[["first_score", "second_score"]], rtol=0, atol=1e-7)
    np.testing.assert_array_equal(df.chosen, df["first"] ^ scores.argmax(axis=1))
    # Rebuild the trace from the recorded sensory stream and contact outcomes.
    w = np.zeros(5068)
    for i, row in enumerate(df.itertuples()):
        if i == split:
            fork = w.copy()
        if i == split+4:
            w = fork
        np.testing.assert_array_equal(traces[i], w)
        path = paths[paths.trial == i]
        assert (path.episode == row.episode).all()
        audit_path(path, row)
        assert (row.mn9 < 0) == (row.contact < 0)
        if row.contact >= 0:
            z = obs[i]-center[d[i, :, 0].astype(int)]
            idx = row.first ^ row.chosen
            contrast = z[idx]-z[1-idx]
            vector = contrast/max(np.linalg.norm(contrast), 1.)
            w = .6*w+(vector if row.mn9 >= 30 else -vector)
    keep = [k for k in RECORD if k not in ("sugar", "mn9")]
    for arr in (traces, obs, d, df[keep].to_numpy()):
        np.testing.assert_array_equal(arr[split], arr[split+4])
    np.testing.assert_array_equal(*(paths.loc[paths.trial == j, PATH[1:]].to_numpy()
                                    for j in (split, split+4)))
    df["correct"] = df.contact == df.sugar
    df["delivered"] = df.correct & (df.episode != 5)
    df["taste_ok"] = (df.contact >= 0) & ((df.mn9 >= 30) == df.delivered)
    return df, paths, obs, d


def metrics(df):
    before = df[df.offset < 0]
    arms = df[df.offset >= 0]
    pairs = arms.pivot(index=["history","initial","offset","episode","layout","first"],
                       columns="arm", values="correct").reset_index()
    pairs["paired"] = pairs.move & pairs.stay
    late = pairs[pairs.offset >= 2]
    assert len(df) == 62 and len(before) == 30 and len(late) == 8
    assert not pairs.loc[pairs.offset == 0, "paired"].any()
    acq = before[before.episode.between(2, 4)]
    empty = before[before.episode == 5]
    returned = before[before.episode == 6]
    last = before[before.offset == -1]
    by_history = late.groupby("history").paired.sum()
    by_initial = late.groupby("initial").paired.sum()
    gates = dict(upright=df.up.min() >= .8, taste=df.taste_ok.mean() >= .9,
                 branch_taste=arms[arms.offset == 0].taste_ok.all(),
                 acquisition=acq.correct.sum() >= 10, omission=empty.correct.sum() >= 3,
                 return_after_empty=returned.correct.sum() >= 3, pre_switch=last.correct.sum() >= 3,
                 late=late.paired.sum() >= 6, both_directions=by_initial.min() >= 3,
                 every_history=by_history.min() >= 1)
    print("first paired offset", pairs[pairs.paired].groupby("history").offset.min().reindex(range(4)).tolist())
    print("late", by_history.tolist(), by_initial.tolist(), "early, omission, return, last",
          [int(g.correct.sum()) for g in (acq, empty, returned, last)])
    print("taste", df.taste_ok.sum(), "branch", arms[arms.offset == 0].taste_ok.sum(),
          "min up", df.up.min(), "chosen reached", (df.contact == df.chosen).sum())
    for col in ("layout","first"):
        print(arms.groupby(["arm", col]).correct.agg(["sum","size"]))
    print("misses", df[~df.correct].groupby(["history","arm"]).episode.apply(list).to_dict())
    print("failed", [k for k, v in gates.items() if not v], "pass", all(gates.values()))
    return pairs, gates


def main():
    with np.load("results/exp49zy.npz") as data:
        center = data["center"]
    results = [audit(h, center) for h in range(4)]
    df, paths = [pd.concat([r[i] for r in results], ignore_index=True) for i in [0,1]]
    obs, diag = [np.concatenate([r[i] for r in results]) for i in [2,3]]
    pairs, _ = metrics(df)
    for label, frame in [("results",df), ("traces",paths), ("pairs",pairs)]:
        frame.to_csv(f"docs/49zzp-{label}.csv", index=False)
    np.savez_compressed("docs/49zzp-replay.npz", counts=obs.astype(np.int32), center=center,
                        side=diag[:,:,0].astype(np.int8), mbon=diag[:,:,1:].astype(np.int32))


if __name__ == "__main__":
    main()
