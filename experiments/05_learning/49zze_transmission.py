"""49zze. Diagnostics only. Reconstruct the reference drive after the fact."""
from importlib import import_module

import numpy as np
import pandas as pd

rules = import_module("49zw_omissions")
policy = import_module("49z_policy")


def fit(x):
    x = x.reshape(-1, 3, 30)
    rms = np.maximum(1, np.sqrt(np.mean(x*x, axis=(0, 1))))
    z = (x/rms * np.array([1, 1, 2])[None, :, None]).reshape(-1, 30)
    y = np.tile([1, -1, 0], len(x))
    return np.linalg.solve(z.T@z + 10*np.eye(30), z.T@y)/rms


def screen():
    bank = []
    ref = np.load("results/exp49j.npz")["sources"]
    for tag, start, n in [("49za", 490101, 6), ("49zl_far", 490601, 10), ("49zq_far", 490801, 10)]:
        cases = []
        for name in ("local_DM1", "local_DM4", "baseline"):
            c, _, _, _, mb = policy.read(name, range(start, start+n), tag)
            np.testing.assert_array_equal(mb, ref)
            x = c[..., mb].astype(float)
            cases.append(x[:, :, 0]-x[:, ::-1, 1])
        bank.append(np.stack(cases, axis=2))
    x = np.concatenate(bank)
    pred = np.stack([x[i] @ fit(np.delete(x, i, 0)) for i in range(6, 26)])
    ok = pred[:, :, :2]*[1, -1] > 0
    cells, switches = ok.sum(0), ok.all(-1).sum(0)
    print("cells", cells.tolist(), "switches", switches, "total", cells.sum())
    beta = fit(x)
    model = pd.read_csv("docs/49zzb-model.csv")
    model["beta"] = beta
    model.to_csv("docs/49zze-model.csv", index=False)
    return beta, cells.sum() >= 68 and cells.min() >= 16 and switches.min() >= 14


def main():
    df = pd.read_csv("docs/49zzc-results.csv")
    with np.load("results/exp49zy.npz") as data:
        center, ids = data["center"], data["ids"]
    strength = np.load("results/exp49zz_weights.npy")
    with np.load("results/exp49j.npz") as g:
        mask = np.isin(g["post"], g["sources"]) & (g["signed"] > 0)
        edges = np.bincount(g["pre"][mask], minlength=len(g["roots"]))[np.searchsorted(g["roots"], ids)]
    assert edges.sum() == 15535
    counts, sides, differences = [], [], []
    for arm in (0, 1):
        with np.load(f"results/exp49zzc_{arm}.npz") as r:
            x = r["samples"]
            d = r["diagnostics"].reshape(12, 2, 31)
        side = d[:, :, 0].astype(int)
        counts.append(x)
        sides.append(side)
        w = np.zeros(len(ids))
        for t, row in enumerate(df[df.initial == arm].itertuples()):
            i = row.Index
            active = x[t]*strength
            loss = active @ (.8*np.clip(10*w, 0, 1))/active.sum(1)
            df.loc[i, ["first_loss", "second_loss"]] = loss
            df.loc[i, "depressed"] = edges[w > 0].sum()
            differences.append(d[t, 0, 1:]-d[t, 1, 1:])
            z = x[t]-center[side[t]]
            w = rules.update(w, rules.eligibility(z, row.first ^ row.chosen), row.mn9)
    np.savez_compressed("docs/49zze-replay.npz", counts=np.array(counts, dtype=np.int32),
                        side=np.array(sides, dtype=np.int8), center=center, strength=strength, edges=edges)
    sign = 1-2*(df["first"] ^ df.sugar)
    df["drive"] = (df.first_loss-df.second_loss)*sign
    df["spike"] = (df.first_score-df.second_score)*sign
    window = df.episode.between(2, 4) | (df.episode >= 10+df.initial)
    wins = (df.drive[window] > 0).sum()
    median = df.drive[window].median()
    df["agree"] = df.drive*df.spike > 0
    print("drive wins", wins, "median", median, "agreement", df.agree.sum())
    print(df[df.episode > 1].groupby("layout").agg({"drive":"median", "spike":"median", "agree":"sum"}))
    if wins >= 10 and median >= .05 and df.agree.sum() < 18:
        beta, passed = screen()
        df["candidate"] = (np.array(differences) @ beta)*sign
        right = (df.candidate[window] > 0).sum()
        same = (df.candidate*df.drive > 0).sum()
        print("candidate", right, same, "advance", passed and right >= 10 and same >= 18)
    df.to_csv("docs/49zze-transmission.csv", index=False)


if __name__ == "__main__":
    main()
