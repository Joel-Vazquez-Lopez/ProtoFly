"""Matched second-reversal choice interventions."""
from importlib import import_module
import numpy as np
import pandas as pd

cj = import_module("49zzcj_second")
conditions = ["fork","one","decay","both"]


def inputs():
    d = pd.read_csv("docs/49zzcj-results.csv",float_precision="round_trip")
    paths = pd.read_csv("docs/49zzcj-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzcj-replay.npz") as f:
        a = dict(f)
    pairs,gates = cj.audit(d,paths,a)
    assert all(gates.values())
    pd.testing.assert_frame_equal(pairs,pd.read_csv("docs/49zzcj-pairs.csv"))
    m = d[d.arm=="move"]
    assert m.correct.eq(m.offset>=2).all()
    return m[m.offset==2],a


def simulate(block,edges,trial):
    d,a = inputs()
    edges.use_reference = True
    for row in d.itertuples():
        if row.history%2!=block:
            continue
        i = row.Index
        w = a["traces"]
        runs = []
        for name,trace in zip(conditions,[w[i-2],w[i-1],.6*w[i-1],w[i]]):
            edges.trace = trace.copy()
            edges.log.clear()
            edges.whole.clear()
            x,diag,scores = trial(row.seed,row.layout,row.first,observe_only=True)
            runs.append((x,diag,scores))
            print(row.history,name,flush=True)
        obs,diag,scores = zip(*runs)
        np.savez_compressed(f"results/exp49zzck_{row.history}.npz",obs=obs,diag=diag,scores=scores)


def audit(r):
    d,a = inputs()
    assert r["obs"].shape==(32,2,5068) and r["diag"].shape==(32,2,31)
    scores = cj.ci.ch.reconstruct(pd.DataFrame({"policy":np.ones(32)}),r,np.zeros((32,2)))
    np.testing.assert_allclose(scores,r["scores"],rtol=0,atol=1e-7)
    rows = []
    for row in d.itertuples():
        for j,name in enumerate(conditions):
            k = 4*row.history+j
            f,s = r["scores"][k]
            chosen = row.first^int(s>f)
            if name=="both":
                for key in ["obs","diag"]:
                    np.testing.assert_array_equal(r[key][k],a[key][row.Index])
                np.testing.assert_allclose([f,s],[row.first_score,row.second_score],rtol=0,atol=1e-7)
                assert chosen==row.chosen
            margin = (f-s)*(1-2*(row.first^row.sugar))
            rows.append([row.history,row.initial,row.seed,name,chosen,margin,chosen==row.sugar])
    g = pd.DataFrame(rows,columns="history initial seed condition chosen margin correct".split())
    totals = g.groupby("condition").correct.sum()
    passed = (totals.both==8 and totals.drop("both").max()<=1 and (g.margin!=0).all())
    return g,passed


if __name__=="__main__":
    data = {k:[] for k in ["obs","diag","scores"]}
    for h in range(8):
        with np.load(f"results/exp49zzck_{h}.npz") as r:
            for k in data:
                data[k].append(r[k])
    data = {k:np.concatenate(v) for k,v in data.items()}
    g,passed = audit(data)
    print(g.pivot(index="history",columns="condition",values="margin"))
    print(g.groupby(["initial","condition"]).correct.sum(),passed)
    g.to_csv("docs/49zzck-results.csv",index=False)
    np.savez_compressed("docs/49zzck-replay.npz",**data)
