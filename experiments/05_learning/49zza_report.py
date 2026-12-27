"""49zza. Independent per-KC reconstruction from aggregated graph contacts."""
from importlib import import_module

import numpy as np
import pandas as pd

audit_path = import_module("49zv_report").audit_path


def score(x, w, strength):
    base = x*strength
    return (base @ (.8*np.clip(w*10, 0, 1)))/base.sum(axis=1)


def report():
    center = np.load("results/exp49zy.npz")["center"]
    strength = np.load("results/exp49zz_weights.npy")
    frames, paths, samples = [], [], []
    for block in (0, 1):
        with np.load(f"results/exp49zza_{block}.npz") as r:
            x = r["samples"]
            diag = r["diagnostics"].reshape(12, 2, 6)
            df = pd.DataFrame(r["records"], columns=("initial episode seed layout first sugar chosen contact mn9 ms "
                                                     "up first_score second_score").split())
            path = pd.DataFrame(r["trajectories"], columns=("initial episode ms near1 right1 near4 right4 diff1 diff4 "
                                                           "direction count walking x y yaw up d1 d4").split())
        for col in df.columns[:10]:
            df[col] = df[col].astype(int)
        assert x.shape == (12, 2, 5068) and len(df) == 12
        w, last = np.zeros(5068), np.zeros(5068)
        for t, row in enumerate(df.itertuples()):
            assert row.seed == 492101+t and row.sugar == block ^ int(t >= 7+block)
            assert row.first == (t//2)%2 and row.layout == t%2 and row.episode == t+1
            audit_path(path, row)
            scores = score(x[t], w, strength)
            np.testing.assert_allclose(scores, [row.first_score, row.second_score], rtol=0, atol=1e-7)
            np.testing.assert_allclose(scores, diag[t,:,3], rtol=0, atol=1e-7)
            if t == 0:
                assert not diag[t,:,4].any() and not scores.any()
            assert diag[t,:,5].min() >= .2-1e-12 and diag[t,:,5].max() <= 1
            selected = int(scores[1] > scores[0])
            assert row.chosen == row.first ^ selected
            df.loc[t, "zero"] = row.first ^ int(score(x[t], last, strength).argmax())
            df.loc[t, "never"] = row.first
            df.loc[t, "lower_mbon"] = row.first ^ int(diag[t,:,1].argmin())
            df.loc[t, "first_mbon"], df.loc[t, "second_mbon"] = diag[t,:,1]
            df.loc[t, "weakened"] = diag[t,0,4]
            df.loc[t, "min_scale"] = diag[t,0,5]
            df.loc[t, "error"] = abs(scores-diag[t,:,3]).max()
            df.loc[t, "side_errors"] = (diag[t,:,0] != np.array([row.layout ^ row.first,
                                                                  1-(row.layout ^ row.first)])).sum()
            if row.contact >= 0:
                z = x[t]-center[diag[t,:,0].astype(int)]
                delta = z[selected]-z[1-selected]
                last = delta/max(1., np.linalg.norm(delta))*(1 if row.mn9 >= 30 else -1)
                w = .6*w+last
        frames.append(df)
        paths.append(path)
        samples.append(x)
    # Minimal derived arrays for verifying the readout without Brian2.
    np.savez_compressed("docs/49zza-replay.npz", counts=np.stack(samples).astype(np.int32),
                        side=np.stack([np.load(f"results/exp49zza_{i}.npz")["diagnostics"][:,0].reshape(12,2)
                                       for i in (0,1)]).astype(np.int8), center=center, strength=strength)
    df = pd.concat(frames, ignore_index=True)
    df["correct"] = df.contact == df.sugar
    df["delivered"] = df.correct & (df.episode != 5)
    df["taste_ok"] = (df.contact >= 0) & ((df.mn9 >= 30) == df.delivered)
    df.to_csv("docs/49zza-results.csv", index=False)
    pd.concat(paths).to_csv("docs/49zza-traces.csv", index=False)
    print(df[["initial","episode","sugar","contact","mn9","correct","zero","lower_mbon","weakened"]].to_string(index=False))
    offset = df.episode-8-df.initial
    acq = df[df.episode.between(2, 4)]
    late = df[offset >= 2]
    restored = df[df.episode == 6]
    print("taste", df.taste_ok.sum(), "acquisition", acq.correct.sum(), "omission and return",
          df[df.episode.between(5,6)].correct.sum(), "late", late.correct.sum(), "up", df.up.min(),
          "max error", df.error.max(), "side errors", df.side_errors.sum())
    print("controls (zero, never) late", [(late[k] == late.sugar).sum() for k in ("zero", "never")])
    print("lower MBON correct", (df.lower_mbon == df.sugar).sum(), "ties", (df.first_mbon == df.second_mbon).sum())
    print("paired samples differing", (samples[0] != samples[1]).any(axis=2).sum())
    print("pass", df.taste_ok.sum() >= 22 and acq.correct.sum() >= 5 and
          df[df.episode.between(5,6)].correct.all() and late.correct.sum() >= 4 and
          df[offset.between(0,2)].groupby("initial").correct.any().all() and df.up.min() >= .8 and
          (restored.zero != restored.sugar).all())


if __name__ == "__main__":
    report()
