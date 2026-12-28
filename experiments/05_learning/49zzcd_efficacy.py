"""49zzcd. Compare an engineered efficacy reference across frozen histories."""
from importlib import import_module

import numpy as np
import pandas as pd


def evaluate(tag,weights):
    d = pd.read_csv(f"docs/49zz{tag}-results.csv")
    with np.load(f"docs/49zz{tag}-replay.npz") as r:
        traces = r["traces"]
        x = r["obs" if "policy" in d else "counts"]
    if "policy" not in d:
        d["policy"] = 0
    d["cohort"] = tag
    factors = import_module("49zz_drive").scale(4*traces)
    assert factors.min()>=.2-1e-12 and factors.max()<=1
    base = x*weights
    assert (base.sum(2)>0).all()
    loss = 1-(base*factors[:,None,:]).sum(2)/base.sum(2)
    assert (loss[d.episode==1]==0).all()
    d["first_loss"],d["second_loss"] = loss.T
    d["tie"] = loss[:,0]==loss[:,1]
    d["efficacy"] = (loss.argmax(axis=1)^d["first"])==d.sugar
    if tag=="bw":
        ref = pd.read_csv("docs/49zzcb-stages.csv").query("mode=='original'")
        margin = (loss[:,0]-loss[:,1])*(1-2*d.target_order)
        np.testing.assert_allclose(margin.loc[ref.trial],ref.efficacy,atol=1e-10)
    rows = []
    for policy,g in d.groupby("policy"):
        for key in ["correct","efficacy"]:
            a = g[g.episode.between(2,6)].groupby("sugar")[key].sum()
            b = g[g.episode==6].groupby("initial")[key].sum()
            pairs = g[g.offset>=1].groupby(["initial","history","offset"])[key].all().reset_index()
            late = pairs[pairs.offset>=2]
            c = late.groupby("initial")[key].sum()
            minimum = late.groupby("history")[key].sum().min()
            if key=="correct":
                baseline = c.sum()
            passed = (a.min()>=17 and b.min()>=3 and c.min()>=6 and minimum>=1 and c.sum()>=baseline)
            rows.append([tag,policy,key,*a,*b,*c,minimum,pairs.loc[pairs.offset==1,key].sum(),
                         g.tie.sum() if key=="efficacy" else (g.first_score==g.second_score).sum(),passed])
    return d["cohort policy history episode arm offset initial first sugar first_loss second_loss tie correct efficacy".split()],rows


def main():
    with np.load("docs/49zzcb-weights.npz") as r:
        weights = r["matrix"].sum(1)
    parts,rows = [],[]
    for tag in ["w","am","ap","bw"]:
        d,summary = evaluate(tag,weights)
        parts.append(d)
        rows.extend(summary)
    s = pd.DataFrame(rows,columns="cohort policy model early0 early1 return0 return1 late0 late1 minimum plus1 ties passed".split())
    print(s.to_string(index=False))
    s.to_csv("docs/49zzcd-summary.csv",index=False)
    pd.concat(parts).to_csv("docs/49zzcd-decisions.csv",index=False)


if __name__=="__main__":
    main()
