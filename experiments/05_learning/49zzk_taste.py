"""49zzk. Historical calibration and a fixed-observation sensitivity test."""
import numpy as np
import pandas as pd


def load(tag):
    df = pd.read_csv(f"docs/{tag}-results.csv")
    df = df[df.contact >= 0].copy()
    if tag == "49zv":
        df["delivered"] = df.contact == df.sugar
    df["tag"] = tag
    return df


def replay(df, threshold):
    margins = []
    with np.load("docs/49zzj-49zzh.npz") as data:
        counts, side, center, strength = (data[key] for key in ("counts", "side", "center", "strength"))
    for arm in (0, 1):
        trace = np.zeros(len(strength))
        for row in df[df.initial == arm].itertuples():
            t = row.episode-1
            x = counts[arm, t]
            inputs = x*strength
            loss = inputs @ np.clip(32*trace, 0, .8)/inputs.sum(axis=1)
            intended = row.sugar ^ row.first
            margins.append(loss[intended]-loss[1-intended])
            centered = x-center[side[arm, t]]
            idx = row.first ^ row.chosen
            contrast = centered[idx]-centered[1-idx]
            sign = 1 if row.mn9 >= threshold else -1
            trace = .6*trace + sign*contrast/max(np.linalg.norm(contrast), 1)
    return np.array(margins)


def main():
    tags = ["49zv", "49zx", "49zza", "49zzc", "49zzf", "49zzh"]
    frames = [load(tag) for tag in tags]
    train = pd.concat(frames[:3])
    candidate = int(train.loc[~train.delivered, "mn9"].max())+1
    print("candidate", candidate)
    rows = []
    for threshold in (30, candidate):
        for tag, df in zip(tags, frames):
            hit = df.mn9 >= threshold
            rows.append([threshold, tag, len(df), df.delivered.sum(),
                         (hit & ~df.delivered).sum(), (~hit & df.delivered).sum()])
    summary = pd.DataFrame(rows, columns="threshold tag contacts delivered fp fn".split())
    print(summary.to_string(index=False))
    summary.to_csv("docs/49zzk-errors.csv", index=False)
    test = summary[summary.tag.isin(tags[3:])]
    a, b = [test[test.threshold == t] for t in (30, candidate)]
    print("taste screen", (b.fp.to_numpy() <= a.fp.to_numpy()).all() and b.fn.sum() < a.fn.sum())
    df = frames[-1]
    result = df["initial episode delivered mn9".split()].copy()
    result["changed"] = (df.mn9 >= candidate) != (df.mn9 >= 30)
    result["old"] = replay(df, 30)
    result["new"] = replay(df, candidate)
    ref = pd.read_csv("docs/49zzj-margins.csv")
    np.testing.assert_allclose(result.old, ref[ref.tag == "49zzh"].drive, atol=1e-10)
    window = df.episode.between(2, 4) | (df.episode >= 10+df.initial)
    print(result[result.changed | ((result.old-result.new).abs() > 1e-10)].to_string(index=False))
    print("window", (result.loc[window, ["old", "new"]] > 0).sum().to_dict())
    result.to_csv("docs/49zzk-margins.csv", index=False)


if __name__ == "__main__":
    main()
