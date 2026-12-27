"""49zzm. Compare recorded bilateral scores with their right component."""
import numpy as np
import pandas as pd


def audit(tag, model):
    df = pd.read_csv(f"docs/{tag}-results.csv")
    ctrl = "49zzc" if tag == "49zzf" else tag
    baseline = pd.read_csv(f"docs/{ctrl}-control.csv")
    counts = pd.read_csv(f"docs/{tag}-counts.csv")
    c = counts.set_index(["arm", "episode", "sample_order"])[model.root.astype(str)]
    score = df[["initial", "episode", "layout", "sugar"]].copy()
    live = "right" if tag == "49zzl" else "full"
    score["tag"] = tag
    score["live"] = live
    score["window"] = df.episode.between(2, 4) | (df.episode >= 10+df.initial)
    score["omission"] = df.episode.between(5, 6)
    assert score.window.sum() == 11 and score.omission.sum() == 4
    sign = 1-2*(df["first"] ^ df.sugar)
    for prefix, rows in [("", df), ("control_", pd.concat([baseline, baseline], ignore_index=True))]:
        np.testing.assert_array_equal(rows[["episode","seed","first","layout"]], df[["episode","seed","first","layout"]])
        pair = np.stack([c.loc[list(zip(rows.arm, rows.episode, [k]*len(rows)))].to_numpy() for k in (1, 2)])
        for side in ["right", "left", "full"]:
            weights = model.beta if side == "full" else model.beta.where(model.side == side, 0)
            prediction = pair @ weights.to_numpy()
            score[prefix+side] = (prediction[0]-prediction[1])*sign
            if side == live:
                np.testing.assert_allclose(prediction.T, rows[["first_score","second_score"]], rtol=0, atol=1e-7)
        np.testing.assert_allclose(score[prefix+"left"]+score[prefix+"right"], score[prefix+"full"], atol=1e-7)
    score["lost"] = (score.right > 0) & (score.full < 0)
    score["rescued"] = (score.right < 0) & (score.full > 0)
    score["tie"] = (score.right == 0) | (score.full == 0)
    score["net"] = score.lost.astype(int)-score.rescued.astype(int)
    return score


def main():
    cells = pd.read_csv("docs/49zzg-cells.csv", float_precision="round_trip")
    df = pd.concat([audit(tag, cells) for tag in ("49zzc", "49zzf", "49zzh", "49zzl")], ignore_index=True)
    df.to_csv("docs/49zzm-decisions.csv", index=False)
    for phase in ("window", "omission"):
        rows = df[df[phase]]
        summary = rows.groupby("tag")[["lost","rescued","tie","net"]].sum()
        for col in ("right","full","control_right","control_full"):
            summary[col] = (rows[col] > 0).groupby(rows.tag).sum()
        print(phase, summary.to_string())
        strong = rows[rows.tag != "49zzc"]
        for key in ("layout","sugar"):
            print(key, strong.groupby(key).net.sum().to_dict())
        primary = summary.drop("49zzc")
        if phase == "window":
            print("consistent", (primary.net > 0).all() and primary.net.sum() >= 4)
        print("right passes all", (primary.right >= (10 if phase == "window" else 4)).all())


if __name__ == "__main__":
    main()
