"""Frozen CB0480 rule on disjoint halves of each taste panel."""
from importlib import import_module

import numpy as np
import pandas as pd

fd = import_module("49zzfd_sources")


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    cb = import_module("49zzdi_onset").CB
    ids = np.searchsorted(roots,[*fd.leaders().source,*cb])
    d = pd.read_csv("docs/49zzbv-contacts.csv")
    samples = []
    for q in d.itertuples():
        panel = np.searchsorted(roots,import_module("49zzbn_balanced").subtype_roots(q.panel))
        with np.load(f"results/exp49zzbv_{q.panel}_{q.history}.npz") as r:
            late = r["whole"][0]
            x = late[panel[q.part::2]]
            np.testing.assert_array_equal([x.sum(),x.min(),late[panel[1-q.part::2]].sum(),*late[ids[3:]]],
                                          [q.sensory,q.minimum,q.inactive,q.left,q.right])
            samples.append([q.panel,q.history,q.part,*r["early"][0,ids[:3]],late[ids[2]],*late[ids[3:]]])
    return pd.DataFrame(samples,columns="panel history part right_225 left_225 left_480 late_480 left right".split())


def audit(d):
    assert len(d)==16 and (d.part==(d.history//2)%2).all()
    ref = pd.read_csv("docs/49zzbv-contacts.csv")
    keys = ["panel","history","part","left","right"]
    pd.testing.assert_frame_equal(d[keys],ref[keys],check_dtype=False)
    threshold = pd.read_csv("docs/49zzfd-summary.csv").query("ms==100").set_index("group").threshold
    assert 4<threshold.left_CB0480<5 and 5<threshold.trio<6
    rows = []
    for panel,g in d.groupby("panel"):
        preds = [g.left_480>=5,g.left_480+g.left_225+g.right_225>=6,g[["left","right"]].min(axis=1)>=2]
        for name,pred in zip(["CB0480","trio","CB0573"],preds):
            ok = pred==(panel=="LB3c")
            split = [ok[g.history%2==i].sum() for i in [0,1]]+[ok[g.part==i].sum() for i in [0,1]]
            rows.append([panel,name,pred.sum(),ok.sum(),*split,ok.sum()>=7 and min(split)>=3])
    return pd.DataFrame(rows,columns="panel rule detected correct even odd A B passed".split())


if __name__=="__main__":
    d = collect()
    s = audit(d)
    print(d.to_string(index=False))
    print(s.to_string(index=False))
    d.to_csv("docs/49zzfe-counts.csv",index=False)
    s.to_csv("docs/49zzfe-summary.csv",index=False)
