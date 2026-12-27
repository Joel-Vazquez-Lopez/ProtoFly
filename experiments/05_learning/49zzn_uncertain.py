"""49zzn. Replay the signed memory update on saved histories only."""
import numpy as np
import pandas as pd

RULES = ("standard", "low", "uncertain")


def replay(df, tag):
    with np.load(f"docs/49zzj-{tag}.npz") as r:
        counts, side, center, strength = (r[key] for key in ("counts", "side", "center", "strength"))
    scores = []
    for arm in (0, 1):
        traces = np.zeros((3, len(strength)))
        for row in df[df.initial == arm].itertuples():
            t = row.episode-1
            x = counts[arm, t]
            inputs = x*strength
            loss = (inputs/inputs.sum(axis=1, keepdims=True)) @ np.clip(32*traces.T, 0, .8)
            scores.append((loss[0]-loss[1])*(1-2*(row.sugar ^ row.first)))
            if row.contact < 0:
                continue
            centered = x-center[side[arm, t]]
            idx = row.chosen ^ row.first
            diff = centered[idx]-centered[1-idx]
            vector = diff/max(1., np.linalg.norm(diff))
            for j, threshold in enumerate((30, 17, 30)):
                if j == 2 and 17 <= row.mn9 < 30:
                    continue
                traces[j] = .6*traces[j]+(1 if row.mn9 >= threshold else -1)*vector
    return np.array(scores)


def main():
    ref = pd.read_csv("docs/49zzj-margins.csv")
    frames = []
    for tag in ("49zzf", "49zzh", "49zzl"):
        df = pd.read_csv(f"docs/{tag}-results.csv")
        if tag == "49zzl":
            counts, sides = [], []
            with np.load("docs/49zzj-49zzh.npz") as data:
                center, strength = data["center"], data["strength"]
            for block in (0, 1):
                with np.load(f"results/exp49zzl_{block}.npz") as r:
                    counts.append(r["samples"])
                    sides.append(r["diagnostics"].reshape(12, 2, 31)[:, :, 0])
            np.savez_compressed("docs/49zzj-49zzl.npz", counts=np.array(counts, dtype=np.int32),
                                side=np.array(sides, dtype=np.int8), center=center, strength=strength)
        g = df["initial episode mn9 delivered contact".split()].copy()
        g["tag"] = tag
        g[list(RULES)] = replay(df, tag)
        if tag != "49zzl":
            np.testing.assert_allclose(g.standard, ref[ref.tag == tag].drive, atol=1e-7, rtol=0)
        frames.append(g)
    df = pd.concat(frames, ignore_index=True)
    df.to_csv("docs/49zzn-uncertain.csv", index=False)
    skipped = df.mn9.between(17, 29)
    selected = df[(df.contact >= 0) & ~skipped]
    errors = ((selected.mn9 >= 30) != selected.delivered).sum()
    print("classified", len(selected), "errors", errors, "skips")
    print(df[skipped].to_string(index=False))
    ok = len(selected) >= .9*len(df) and errors == 0
    for tag, g in df.groupby("tag"):
        window = g.episode.between(2, 4) | (g.episode >= g.initial+10)
        wins = (g.loc[window, list(RULES)] > 0).sum()
        returns = (g.loc[g.episode.between(5, 6), list(RULES)] > 0).sum()
        print(tag, "wins", wins.tolist(), "omission and return", returns.tolist())
        ok &= wins.uncertain >= wins.standard and returns.uncertain == 4
        for arm, h in g.groupby("initial"):
            first = [min(h.loc[(h.episode >= 8+arm) & (h[k] > 0), "episode"], default=13) for k in RULES]
            print(arm, "first", first)
            ok &= first[2] <= first[0]
            if tag == "49zzh" and arm == 1:
                print("episode 12", h.iloc[-1][list(RULES)].tolist())
                ok &= h.iloc[-1].uncertain > 0
    print("eligible", ok)


if __name__ == "__main__":
    main()
