"""49zzo. Matched branches with sugar held on the original odour."""
import argparse
from importlib import import_module

import numpy as np
import pandas as pd

base = import_module("49zzc_report")
reader = import_module("49zzc_reader")


def report(tag):
    model = reader.right_model(pd.read_csv(base.lock, float_precision="round_trip"))
    trials, traces, counts = [], [], []
    for arm in (0, 1):
        start = 7+arm
        switch, stay = [base.audit(name, arm, model) for name in ("49zzl", tag)]
        with np.load(f"results/exp49zzl_{arm}.npz") as a, np.load(f"results/exp{tag}_{arm}.npz") as b:
            np.testing.assert_array_equal(a["samples"][:start+1], b["samples"][:start+1])
            np.testing.assert_array_equal(a["diagnostics"][:2*(start+1)], b["diagnostics"][:2*(start+1)])
            np.testing.assert_array_equal(a["records"][:start], b["records"][:start])
            keep = [0,1,2,3,4,6,7,9,10,11,12]
            np.testing.assert_array_equal(a["records"][start,keep], b["records"][start,keep])
            paths = [r["trajectories"] for r in (a,b)]
            np.testing.assert_array_equal(*(p[p[:,1] <= start+1] for p in paths))
        g = stay[0].iloc[start:].copy()
        g["offset"] = g.episode-1-start
        for key in ["sugar","contact","mn9","up","chosen"]:
            g["switch_"+key] = switch[0][key]
        for k in ["", "switch_"]:
            g[k+"hit"] = g[k+"sugar"] == g[k+"contact"]
            g[k+"taste"] = (g[k+"contact"] >= 0) & ((g[k+"mn9"] >= 30) == g[k+"hit"])
        g["paired"] = g.hit & g.switch_hit
        trials.append(g)
        for out, data in [(traces, stay[1]), (counts, stay[2])]:
            out.append(data[data.episode > start])
    df = pd.concat(trials, ignore_index=True)
    for name, table in [("results", df), ("traces", pd.concat(traces)), ("counts", pd.concat(counts))]:
        table.to_csv(f"docs/49zzo-{name}.csv", index=False)
    first = df[df.offset == 0]
    last = df[df.offset >= 2]
    assert len(df) == 9 and len(first) == 2 and len(last) == 5
    branch = first.taste.all() and first.switch_taste.all() and (first.hit != first.switch_hit).all()
    upright = df[["up","switch_up"]].min().min()
    print(df["initial episode offset contact mn9 switch_contact switch_mn9 paired".split()].to_string(index=False))
    by_arm = last.groupby("initial").paired.sum()
    print("first", branch, "taste", df.taste.sum(), "min upright", upright, "late", by_arm.to_dict())
    print("pass", branch and df.taste.sum() >= 8 and upright >= .8 and
          last.paired.sum() >= 4 and by_arm.min() >= 2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    report("49zzo_full" if parser.parse_args().full else "49zzo")
