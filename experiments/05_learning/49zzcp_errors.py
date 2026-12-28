"""Audit timing and memory effects of taste errors on the fresh histories."""
from importlib import import_module
import numpy as np
import pandas as pd

co = import_module("49zzco_fresh")


def evaluate():
    d = pd.read_csv("docs/49zzco-results.csv",float_precision="round_trip")
    p = pd.read_csv("docs/49zzco-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzco-replay.npz") as f:
        a = dict(f)
    triples,gates,matched = co.audit(d,p,a)
    assert all(gates.values()) and matched==8
    pd.testing.assert_frame_equal(triples,pd.read_csv("docs/49zzco-triples.csv"))
    assert (d.chosen==d.contact).all()
    with np.load("docs/49zzw-replay.npz") as f:
        center = f["center"]
    rows = []
    for h,g in d[d.arm.isin(["prefix","move"])].groupby("history"):
        w = np.zeros(5068)
        errors = 0
        for row in g.itertuples():
            i = row.Index
            if not errors:
                np.testing.assert_array_equal(w,a["traces"][i])
            if row.offset==2:
                margin = (row.first_score-row.second_score)*(1-2*(row.first^row.sugar))
                rows.append([h,row.initial,row.layout^row.sugar,row.first^row.sugar,
                             errors,np.linalg.norm(w-a["traces"][i]),margin,row.correct])
                break
            errors += int(not row.taste_ok)
            x = a["obs"][i]-center[a["diag"][i,:,0].astype(int)]
            j = row.chosen^row.first
            v = x[j]-x[1-j]
            w = .6*w+(1 if row.stimulus==1 else -1)*(v/max(1.,np.linalg.norm(v)))
    return d[~d.taste_ok],pd.DataFrame(rows,columns="history initial side order errors distance margin correct".split())


if __name__=="__main__":
    errors,summary = evaluate()
    print(errors.to_string(index=False))
    print(summary.to_string(index=False))
    summary.to_csv("docs/49zzcp-traces.csv",index=False)
