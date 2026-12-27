"""49zzq. Conditional error attribution on fixed observations."""
import numpy as np
import pandas as pd

RULES = ["drive", "uncertain", "perfect"]


def margins(frame, counts, side, center, strength):
    out = []
    for row in frame.itertuples():
        if row.episode == 1:
            w = np.zeros((3, len(strength)))
        if row.offset == 0:
            if row.arm == "move":
                fork = w.copy()
            else:
                w = fork.copy()
        x = counts[row.Index]
        active = x*strength
        loss = (active/active.sum(1, keepdims=True)) @ np.clip(32*w.T, 0, .8)
        out.append((loss[0]-loss[1])*(1-2*(row.sugar ^ row.first)))
        if row.contact < 0:
            continue
        z = x-center[side[row.Index]]
        chosen = row.chosen ^ row.first
        delta = z[chosen]-z[1-chosen]
        vector = delta/max(1., np.linalg.norm(delta))
        for j, positive in enumerate((row.mn9 >= 30, row.mn9 >= 30, row.delivered)):
            if j == 1 and 17 <= row.mn9 < 30:
                continue
            w[j] = .6*w[j]+(vector if positive else -vector)
    return np.array(out)


def classify(df):
    return np.select([df.correct, df.contact != df.chosen, df.drive > 0, df.perfect > 0],
                     ["correct", "movement", "reader", "taste"], default="unresolved")


def main():
    df = pd.read_csv("docs/49zzp-results.csv", float_precision="round_trip")
    with np.load("docs/49zzp-replay.npz") as data:
        strength = np.load("docs/49zzj-49zzl.npz")["strength"]
        df[RULES] = margins(df, data["counts"], data["side"], data["center"], strength)
    df["spike"] = (df.first_score-df.second_score)*(1-2*(df["first"] ^ df.sugar))
    df["period"] = np.select([(df.episode > 1) & (df.offset < 0), df.offset >= 2],
                             ["before", "late"], default="excluded")
    df["category"] = classify(df)
    df["agreement"] = df.drive*df.spike > 0
    scored = df[df.period != "excluded"]
    assert len(scored) == 42 and (scored.period == "before").sum() == 26
    errors = scored[~scored.correct]
    freq = errors.category.value_counts()
    print(pd.crosstab(scored.period, scored.category))
    print(errors["history arm episode mn9 drive uncertain perfect spike category".split()].round(4).to_string(index=False))
    print("dominant", freq[(freq >= 3) & (freq*2 > len(errors))].to_dict())
    print("agreement", scored.agreement.sum(), "positive drive", (scored[RULES] > 0).sum().to_dict())
    late = df[df.period == "late"]
    print("late paired drive", (late.groupby(["history","offset"])[RULES].min() > 0).sum().to_dict())
    df.to_csv("docs/49zzq-errors.csv", index=False)


if __name__ == "__main__":
    main()
