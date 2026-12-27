"""49zzw. Replay live paths, compare matched branches, export selected neural counts."""
from importlib import import_module

import numpy as np
import pandas as pd

base = import_module("49zzp_report")
schedule = import_module("49zzw_schedule")


def audit(h, center, tag="49zzw", source=schedule):
    df, paths, obs, d = base.audit(h, center, tag, source)
    with np.load(f"results/exp{tag}_{h}.npz") as r:
        x = r["whole"].reshape(len(df), 2, -1)
        roots = r["roots"]
        traces = r["traces"]
    indices = pd.read_csv("docs/49zzx-routes.csv").drop_duplicates("index").sort_values("index")
    np.testing.assert_array_equal(roots[indices["index"]], indices.root)
    with np.load("docs/49zzx-weights.npz") as w:
        for name, counts in [("kc",obs), ("target",d[:,:,1:])]:
            ix = w["targets" if name == "target" else "kc"]
            np.testing.assert_array_equal(roots[ix],w[name+"_roots"])
            np.testing.assert_array_equal(x[:,:,ix],counts)
    forks = df.index[df.offset == 0]
    np.testing.assert_array_equal(x[forks[0]], x[forks[1]])
    assert not traces[0].any()
    return df,paths,obs,d,x[:,:,indices["index"]],traces


def metrics(df):
    before = df[df.offset < 0]
    core = df[df.episode.between(2,6)]
    arms = df[df.offset >= 0]
    pairs = arms.pivot(index=["history","initial","offset","episode","layout","first"],
                       columns="arm", values="correct").reset_index()
    pairs["paired"] = pairs.move & pairs.stay
    late = pairs[pairs.offset >= 2]
    assert len(df) == 116 and len(before) == 52 and len(late) == 16
    assert not pairs.loc[pairs.offset == 0, "paired"].any()
    assert len(core) == 40 and core.groupby(["sugar","layout","first"]).size().eq(5).all()
    acq = before[before.episode.between(2,4)]
    empty = before[before.episode == 5]
    returned = before[before.episode == 6]
    last = before[before.offset == -1]
    by_history = late.groupby("history").paired.sum()
    by_initial = late.groupby("initial").paired.sum()
    fork = arms[arms.offset == 0]
    gates = dict(upright=df.up.min() >= .8, taste=df.taste_ok.mean() >= .9,
                 branch_taste=fork.taste_ok.all(), acquisition=acq.correct.sum() >= 20,
                 omission=empty.correct.sum() >= 6, return_after_empty=returned.correct.sum() >= 6,
                 return_by_odor=returned.groupby("sugar").correct.sum().min() >= 3,
                 pre_switch=last.correct.sum() >= 6, late=late.paired.sum() >= 12,
                 both_directions=by_initial.min() >= 6, every_history=by_history.min() >= 1)
    summary = pd.DataFrame(index=range(8))
    for label, g in [("acq",acq),("omission",empty),("return",returned),("last",last)]:
        summary[label] = g.groupby("history").correct.sum()
    summary["switch"] = before.groupby("history").switch.first()
    summary["first_pair"] = pairs[pairs.paired].groupby("history").offset.min()
    summary["late"] = by_history
    print(summary.to_string())
    print(summary[["acq","omission","return","last","late"]].sum().to_dict(), "late by initial",by_initial.tolist())
    print("taste", df.taste_ok.sum(), "branch", fork.taste_ok.sum(),
          "min up", df.up.min(), "chosen reached", (df.contact == df.chosen).sum())
    print("taste errors", df.loc[~df.taste_ok, ["history","arm","episode","mn9","delivered"]].values.tolist())
    print("misses", df[~df.correct].groupby(["history","arm"]).episode.apply(list).to_dict())
    print("failed", [k for k, v in gates.items() if not v], "pass", all(gates.values()))
    hit = core.groupby("sugar").correct.sum()
    print("DM1 disadvantage",hit[1]-hit[0] >= 3)
    print(core.groupby(["sugar","target_side","target_order"]).correct.agg(["sum","size"]))
    return pairs,summary,gates


def main(tag="49zzw", source=schedule):
    center = np.load("results/exp49zy.npz")["center"]
    results = [audit(h,center,tag,source) for h in range(8)]
    df, paths = [pd.concat([r[i] for r in results],ignore_index=True) for i in [0,1]]
    obs,d,neurons,traces = [np.concatenate([r[i] for r in results]) for i in [2,3,4,5]]
    df["target_side"] = df.layout ^ df.sugar
    df["target_order"] = df["first"] ^ df.sugar
    df["margin"] = (df.first_score-df.second_score)*(1-2*df.target_order)
    pairs,summary,_ = metrics(df)
    for name,frame in [("results",df),("traces",paths),("pairs",pairs),("summary",summary.rename_axis("history").reset_index())]:
        frame.to_csv(f"docs/{tag}-{name}.csv",index=False)
    roots = pd.read_csv("docs/49zzx-routes.csv").drop_duplicates("index").sort_values("index").root.to_numpy()
    np.savez_compressed(f"docs/{tag}-replay.npz",counts=obs.astype(np.int32),side=d[:,:,0].astype(np.int8),
                        center=center,mbon=d[:,:,1:].astype(np.int32),neurons=neurons,roots=roots,traces=traces)


if __name__ == "__main__":
    main()
