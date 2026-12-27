"""49zzj. Fixed sensory calibration learned from historical, unmodified brains."""
from importlib import import_module

import numpy as np
import pandas as pd

policy = import_module("49z_policy")
NAMES = ["ridge", "total"]


def fit(x, y):
    x0 = x.mean(axis=0)
    z = x-x0
    scale = np.sqrt((z*z).sum(1).mean())
    z /= scale
    y0 = y.mean(axis=0)
    dual = np.linalg.solve(z @ z.T+.1*np.eye(len(z)), y-y0)
    weights = z.T @ dual/scale
    return weights, y0-x0 @ weights


def train():
    roots = np.load("results/exp49j.npz")["roots"]
    ids = np.load("results/exp49zy.npz")["ids"]
    kc = np.searchsorted(roots, ids)
    np.testing.assert_array_equal(roots[kc], ids)
    model = pd.read_csv("docs/49zzb-model.csv", float_precision="round_trip")
    readers = np.stack([model.beta.to_numpy(), -np.ones(30)], axis=1)
    x, y = [], []
    for tag, start, n in [("49za", 490101, 6), ("49zl_far", 490601, 10), ("49zq_far", 490801, 10)]:
        c, _, _, _, mb = policy.read("baseline", range(start, start+n), tag)
        np.testing.assert_array_equal(roots[mb], model.root)
        x.append(c[..., kc].reshape(-1, len(ids)))
        y.append(c[..., mb].reshape(-1, 30) @ readers)
    x, y = np.concatenate(x), np.concatenate(y)
    assert x.shape == (104, 5068)
    weights, intercept = fit(x, y)
    np.savez_compressed("docs/49zzj-fit.npz", ids=ids, x=x, y=y, weights=weights, intercept=intercept)
    return readers, weights


def observations(name, readers, weights):
    samples, target = [], []
    for block in (0, 1):
        with np.load(f"results/exp{name}_{block}.npz") as r:
            samples.append(r["samples"])
            target.append(r["diagnostics"].reshape(-1, 2, 31)[:, :, 1:])
    axis = 1 if name.endswith("_control") else 0
    x = np.stack(samples, axis=axis).reshape(-1, 2, 5068).astype(float)
    m = np.stack(target, axis=axis).reshape(-1, 2, 30).astype(float)
    raw = (m[:, 0]-m[:, 1]) @ readers
    predicted = (x[:, 0]-x[:, 1]) @ weights
    return np.stack([raw, raw-predicted], axis=1)


def replay(tag, df):
    rules = import_module("49zw_omissions")
    center = np.load("results/exp49zy.npz")["center"]
    strength = np.load("results/exp49zz_weights.npy")
    margins, samples, sides = [], [], []
    for arm in (0, 1):
        with np.load(f"results/exp{tag}_{arm}.npz") as r:
            x = r["samples"]
            side = r["diagnostics"].reshape(12, 2, 31)[:, :, 0].astype(int)
        samples.append(x)
        sides.append(side)
        w = np.zeros(len(strength))
        for t, row in enumerate(df[df.initial == arm].itertuples()):
            active = x[t]*strength
            loss = active @ (.8*np.clip(40*w, 0, 1))/active.sum(axis=1)
            margins.append((loss[0]-loss[1])*(1-2*(row.first ^ row.sugar)))
            z = x[t]-center[side[t]]
            w = rules.update(w, rules.eligibility(z, row.first ^ row.chosen), row.mn9)
    np.savez_compressed(f"docs/49zzj-{tag}.npz", counts=np.array(samples, dtype=np.int32),
                        side=np.array(sides, dtype=np.int8), center=center, strength=strength)
    return np.array(margins)


def main():
    readers, weights = train()
    frames, baseline = [], []
    passed = np.ones(2, dtype=bool)
    for tag, ctrl in [("49zzf", "49zzc_control"), ("49zzh", "49zzh_control")]:
        df = pd.read_csv(f"docs/{tag}-results.csv")
        diff = observations(tag, readers, weights)
        np.testing.assert_allclose(diff[:, 0, 0], df.first_score-df.second_score, atol=1e-7, rtol=0)
        ref = observations(ctrl, readers, weights)
        baseline.append(ref)
        sign = (1-2*(df["first"] ^ df.sugar)).to_numpy()[:, None, None]
        diff *= sign
        paired = np.tile(ref, (2, 1, 1))*sign
        window = df.episode.between(2, 4) | (df.episode >= 10+df.initial)
        omission = df.episode.between(5, 6)
        g = df["initial episode sugar layout".split()].copy()
        g["tag"] = tag
        drive = replay(tag, df)
        g["drive"] = drive
        print(tag, "drive window", (drive[window] > 0).sum(), np.median(drive[window]),
              "omission and return", drive[omission], "agree", (drive*diff[:, 0, 0] > 0).sum())
        for i, method in enumerate(NAMES):
            for j, stage in enumerate(["raw", "adjusted"]):
                key = method+"_"+stage
                g[key] = diff[:, j, i]
                g[key+"_control"] = paired[:, j, i]
                hit = g[key] > 0
                wins = hit[window].sum()
                control = (g.loc[window, key+"_control"] > 0).sum()
                by = hit[window].groupby(df.sugar).sum()
                print(tag, key, wins, control, by.tolist(), hit[omission].sum())
                if j == 1:
                    passed[i] &= wins >= 10 and by.min() >= 4 and hit[omission].all() and wins-control >= 2.75
        frames.append(g)
    for x, label in zip([*baseline, np.concatenate(baseline)], ["original", "fresh", "combined"]):
        rms = np.sqrt(np.mean(x*x, axis=0))
        print(label, "raw/adjusted RMS", rms.tolist())
        passed &= rms[1] <= rms[0]*(.85 if label == "combined" else 1.)
    print("advance", dict(zip(NAMES, passed.tolist())))
    pd.concat(frames).to_csv("docs/49zzj-margins.csv", index=False)


if __name__ == "__main__":
    main()
