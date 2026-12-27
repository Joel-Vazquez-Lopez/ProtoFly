"""Audit 49zx choices without running the network or supplying the reward schedule."""
from importlib import import_module

import numpy as np
import pandas as pd

audit_path = import_module("49zv_report").audit_path


def replay(samples, run):
    w = np.zeros(53)
    last = w.copy()
    rows = []
    for r in run.itertuples():
        obs = samples[r.episode-1]
        scores = obs @ w
        np.testing.assert_allclose(scores, [r.first_score, r.second_score], rtol=0, atol=1e-7)
        selected = int(scores[1] > scores[0])
        assert r.chosen == r.first ^ selected
        zero = r.first ^ int((obs[1]-obs[0]) @ last > 0)
        rows.append([zero, r.first, np.linalg.norm(w), np.max(abs(scores-[r.first_score,r.second_score]))])
        if r.contact >= 0:
            assert r.mn9 >= 0
            diff = obs[selected]-obs[1-selected]
            norm = np.linalg.norm(diff)
            last = diff/norm if norm else np.zeros_like(w)
            if r.mn9 < 30:
                last = -last
            w = .6*w+last
        else:
            assert r.mn9 == -1
    return np.array(rows)


def report():
    frames, paths, observations = [], [], []
    for block in (0, 1):
        with np.load(f"results/exp49zx_{block}.npz") as r:
            samples = r["samples"]
            df = pd.DataFrame(r["records"], columns=("initial episode seed layout first sugar chosen contact mn9 ms "
                                                     "up first_score second_score").split())
            path = pd.DataFrame(r["trajectories"], columns=("initial episode ms near1 right1 near4 right4 diff1 diff4 "
                                                           "direction count walking x y yaw up d1 d4").split())
        for col in df.columns[:10]:
            df[col] = df[col].astype(int)
        assert samples.shape == (12, 2, 53) and len(df) == 12
        for i, row in enumerate(df.itertuples()):
            assert row.seed == 492001+i and row.sugar == block ^ int(i >= 7+block)
            assert row.first == (i//2)%2 and row.layout == i%2 and row.episode == i+1
            audit_path(path, row)
        df[["zero", "never", "weight_norm", "error"]] = replay(samples, df)
        frames.append(df)
        paths.append(path)
        observations.append(samples)
    np.testing.assert_array_equal(*observations)
    features = pd.DataFrame(observations[0].reshape(24, 53).astype(int),
                            columns=[f"orn_group_{i}" for i in range(53)])
    features.insert(0, "sample_order", np.tile([1, 2], 12))
    features.insert(0, "episode", np.repeat(np.arange(1, 13), 2))
    features.to_csv("docs/49zx-samples.csv", index=False)
    pd.concat(paths).to_csv("docs/49zx-traces.csv", index=False)
    df = pd.concat(frames, ignore_index=True)
    df["correct"] = df.contact == df.sugar
    df["delivered"] = df.correct & (df.episode != 5)
    df["taste_ok"] = (df.contact >= 0) & ((df.mn9 >= 30) == df.delivered)
    df.to_csv("docs/49zx-results.csv", index=False)
    print(df[["initial","episode","sugar","contact","mn9","correct","zero","never"]].to_string(index=False))
    offset = df.episode-8-df.initial
    acq = df[df.episode.between(2, 4)]
    late = df[offset >= 2]
    restored = df[df.episode == 6]
    print("taste", df.taste_ok.sum(), "acquisition", acq.correct.sum(), "omission and return",
          df[df.episode.between(5,6)].correct.sum(), "late", late.correct.sum(), "up", df.up.min(),
          "max error", df.error.max())
    print("controls (zero, never) late", [(late[k] == late.sugar).sum() for k in ("zero", "never")])
    print("pass", df.taste_ok.sum() >= 22 and acq.correct.sum() >= 5 and
          df[df.episode.between(5,6)].correct.all() and late.correct.sum() >= 4 and
          df[offset.between(0,2)].groupby("initial").correct.any().all() and df.up.min() >= .8 and
          (restored.zero != restored.sugar).all())


if __name__ == "__main__":
    report()
