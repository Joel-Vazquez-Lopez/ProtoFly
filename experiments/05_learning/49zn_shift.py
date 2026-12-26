"""49zn. Audit both geometries and score the combined robustness screen."""
from importlib import import_module

import pandas as pd


def main():
    report = import_module("49zm_report").report
    df = pd.concat([report("fresh", shift) for shift in (0, 1)], ignore_index=True)
    df.to_csv("docs/49zn-shift.csv", index=False)
    print(df.groupby(["arm", "far"])[["correct", "wrong", "timeout"]].sum())
    live = df[df.arm == "live"]
    groups = live.groupby(["geometry", "layout", "reward"])
    print(groups[["correct", "wrong", "timeout"]].sum())
    switches = live.groupby(["geometry", "layout", "seed"]).correct.min().groupby(level=[0, 1]).sum()
    print("switches", switches, "min up", df.up.min())
    advantage = live.correct.mean()-df[df.arm == "blind"].correct.mean()
    print("advantage", advantage, "pass", groups.correct.sum().min() >= 8 and
          groups.wrong.sum().max() <= 1 and switches.min() >= 8 and df.up.min() >= .8 and
          live.loc[live.correct == 1, "changes"].min() >= 1 and advantage >= .30)


if __name__ == "__main__":
    main()
