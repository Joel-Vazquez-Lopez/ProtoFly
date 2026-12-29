"""Taste presence from observed pooled contact receptor counts."""
from importlib import import_module

import numpy as np
import pandas as pd

ho = import_module("49zzho_score")


def receptors():
    ids = np.concatenate([ho.ff.bn.subtype_roots(k) for k in ["LB3c","LB3d"]])
    assert len(np.unique(ids))==24
    return np.sort(ids)


def audit():
    rows = []
    for tag in ["ff","ho"]:
        with np.load(f"docs/49zz{tag}-replay.npz") as f:
            if tag=="ho":
                d,_,_ = ho.audit(**dict(f))
                trio = d.subset7.to_numpy().reshape(9,16).T
            else:
                ho.ff.audit(**dict(f))
            x = f["counts"][:,:,-1,5:]
            assert x.shape==(16,9,24)
            for i,a in enumerate(x):
                for j,v in enumerate(a):
                    total = int(v.sum())
                    present = total>=1
                    pred = (1 if trio[i,j]>60 else 2 if present else 0) if tag=="ho" else -1
                    truth = 0 if j==8 else j%2+1
                    arm = "omit" if j==8 else ho.ff.ARMS[j//2]
                    off = total if not truth else v[12:].sum() if truth==1 else v[:12].sum()
                    rows.append([tag,i,arm,truth,total,off,present,pred])
    d = pd.DataFrame(rows,columns="archive history arm truth total other_panel present predicted".split())
    d["correct"] = d.present==(d.truth!=0)
    s = d.groupby(["archive","arm","truth"]).agg(n=("total","size"),minimum=("total","min"),
         maximum=("total","max"),other_max=("other_panel","max"),correct=("correct","sum")).reset_index()
    h = d[d.archive=="ho"]
    g = pd.DataFrame([dict(stimulated=d[d.truth!=0].present.sum(),false_alarms=d[d.truth==0].present.sum(),
                           three_way=(h.predicted==h.truth).sum(),passed=d.correct.all() and (h.predicted==h.truth).all())])
    return d,s,g


if __name__=="__main__":
    d,s,g = audit()
    print(g.to_string(index=False))
    print(s.to_string(index=False))
    for k,v in zip(["contacts","groups","gates"],[d,s,g]):
        v.to_csv("docs/49zzhu-"+k+".csv",index=False)
