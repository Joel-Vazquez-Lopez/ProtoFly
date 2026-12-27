"""49zzd. Paired diagnostics, unavailable at decision time."""
import pandas as pd


def contrast(df):
    return (df.first_score - df.second_score)*(1-2*df["first"])


def main():
    df = pd.read_csv("docs/49zzc-results.csv")
    control = pd.read_csv("docs/49zzc-control.csv").set_index("episode")
    sign = 1-2*df.sugar
    df["margin"] = contrast(df)*sign
    df["baseline"] = df.episode.map(contrast(control))*sign
    df["shift"] = df.margin-df.baseline
    df["window"] = df.episode.between(2, 4) | (df.episode >= 10+df.initial)
    assert (df[df.episode == 1]["shift"] == 0).all()
    pairs = df.pivot(index="episode", columns="initial", values="margin")
    delta = pairs.sum(axis=1).drop([1, 8, 9])
    df["paired"] = df.episode.map(delta)
    report = df["initial episode sugar chosen contact margin baseline shift window paired".split()]
    report.to_csv("docs/49zzd-margin.csv", index=False)
    print(report.round(3).to_string(index=False))
    window = df[df.window]
    good = window["shift"] > 0
    by_odor = good.groupby(window.sugar).sum()
    assert len(window) == 11 and len(delta) == 9
    print("positive changes", by_odor.to_dict(), "consistent", good.sum() >= 9 and by_odor.min() >= 4)
    print("wrong with positive shift", (good & (window.margin <= 0)).sum(),
          "negative shifts", (window["shift"] < 0).sum(),
          "correct to wrong", ((window.baseline > 0) & (window.margin <= 0)).sum())
    print("ordered", (delta > 0).sum(), "pass", (delta > 0).sum() >= 8)
    for arm in [df, control]:
        print("chosen reached", (arm.contact == arm.chosen).sum(), len(arm))


if __name__ == "__main__":
    main()
