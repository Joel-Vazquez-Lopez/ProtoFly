"""Matched physical reward reassignment on the original first walks."""
from importlib import import_module

import numpy as np
import pandas as pd

hp = import_module("49zzhp_score")


def audit(**data):
    with np.load("docs/49zzhp-replay.npz") as f:
        ref = dict(f)
    b,z,_ = hp.audit(**ref)
    d,q,_ = hp.audit(**data,opposite=True)
    np.testing.assert_array_equal(data["seeds"],ref["seeds"])
    np.testing.assert_array_equal(data["roots"],ref["roots"])
    for key in ["obs","diag","scores"]:
        np.testing.assert_array_equal(data[key][:,0],ref[key][:,0])
        np.testing.assert_array_equal(data[key][:,2],ref[key][:,2])
    def paths(r):
        return np.split(r["paths"],np.cumsum(r["lengths"])[:-1])[::2]
    for v,w in zip(paths(data),paths(ref),strict=True):
        np.testing.assert_array_equal(v,w)
    np.testing.assert_array_equal(data["feedback"][:,0,:2],ref["feedback"][:,0,:2])
    np.testing.assert_array_equal(q.zero,~z.zero)
    a = q[["history","initial","received","swapped","learned","zero"]].copy()
    a["opposite_taste"] = d.stimulus.to_numpy()[::2]+b.stimulus.to_numpy()[::2]==3
    a["opposite_trace"] = (data["traces"][:,0]==-ref["traces"][:,0]).all(1)
    for k in ["obs","diag","scores"]:
        a[k+"_match"] = (data[k][:,1]==ref[k][:,3]).reshape(16,-1).all(1)
    a["prediction_match"] = q.learned==~z.reversed
    a["both"] = q.learned&z.learned
    g = dict(reached=(d.chosen==d.contact).all(),upright=d.up.min()>=.8,
             detection=(d.received==d.trio).all(),taste=a.opposite_taste.all(),trace=a.opposite_trace.all(),
             predicted=a.prediction_match.all(),neural=a[["obs_match","diag_match","scores_match"]].all().all(),
             acquisition=q.groupby("initial").learned.sum().min()>=7,both=a.both.sum()>=14)
    g["passed"] = all(g.values())
    return d,q,a,pd.DataFrame([g])


if __name__=="__main__":
    data = hp.collect("hq")
    d,q,a,g = audit(**data)
    print(g.to_string(index=False))
    print(d.groupby("episode")[["correct","received","trio","single","bilateral"]].sum())
    for k in ["initial","received","swapped"]:
        print(q.groupby(k)[["learned","zero","reversed"]].sum(),q[k].sum())
    print(d.up.min(),(d.contact==d.chosen).sum(),a.both.sum())
    print(d[d.received].latency.describe())
    for key,v in zip(["walks","choices","paired","gates"],[d,q,a,g]):
        v.to_csv("docs/49zzhq-"+key+".csv",index=False)
    np.savez_compressed("docs/49zzhq-replay.npz",**data)
