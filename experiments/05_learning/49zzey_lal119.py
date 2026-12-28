"""Sensitivity of the GNG decrease and alternate direct PAM routes."""
from importlib import import_module

import numpy as np
import pandas as pd

ex = import_module("49zzex_gng")
dx = ex.eb.dx


def audit():
    e = pd.read_csv("docs/49zzex-edges.csv")
    leaders = pd.read_csv("docs/49zzex-leaders.csv")
    ids = leaders[leaders.scope=="GNG"].source.to_numpy()
    np.testing.assert_array_equal(ids,leaders[leaders.scope=="total"].source)
    with np.load("docs/49zzex-replay.npz") as f:
        n = f["counts"]
    selected = e.source.isin(ids).to_numpy()
    assert selected.sum()==3
    direction = dx.classify(n)[0][selected]
    print("directions",direction)
    records = []
    def diff(x):
        return (x[:,:,0]-x[:,:,1]).mean(2)
    for col in ["gng","weight"]:
        w = e[col].to_numpy()
        total = n@w
        part = n@(w*selected)
        for label,remove in [("none",np.zeros(len(w),bool)),("three",selected)]+[
                (str(root),e.source.eq(root).to_numpy()) for root in ids if col=="weight"]:
            r = n@(w*~remove)
            sign,gain,noise = dx.classify(r[...,None],False)
            for k,tag in enumerate(["bp","bs"]):
                for i,run in enumerate(["dh","dj"]):
                    records.append([col,label,tag,run,diff(total)[k,i],diff(part)[k,i],diff(part)[k,i]/diff(total)[k,i],
                                    gain[k,i,0],noise[k,0],sign[0]])
    d = pd.DataFrame(records,columns="scope removed tag run original contribution fraction residual noise direction".split())
    q = e[e.weight<0].copy()
    for k,tag in enumerate(["bp","bs"]):
        for i,run in enumerate(["dh","dj"]):
            q[tag+"_"+run] = n[k,i,0].mean(0)[q.index]*q.weight
    q = q.sort_values(["bp_dh","source"],ignore_index=True).head(10)
    p = pd.read_csv("docs/49zzeb-paths.csv")
    paths = p[p.source.isin(ids)].copy()
    assert set(paths.source)==set(ids)
    a = pd.read_csv("docs/49zzeb-first.csv")
    b = pd.read_csv("docs/49zzeb-last.csv")
    joined = a[a.source.isin(ids)].merge(b,on="relay")
    keys = ["source","relay","target","w1","w2"]
    pd.testing.assert_frame_equal(joined[keys].sort_values(keys,ignore_index=True),
                                  paths[keys].sort_values(keys,ignore_index=True))
    nodes = pd.read_csv("docs/49zzeb-nodes.csv")
    with np.load("docs/49zzeb-replay.npz") as f:
        x = f["x"]
    idx = pd.Index(nodes.root).get_indexer(paths.relay)
    assert (idx>=0).all()
    paths["firing"] = dx.classify(x[...,idx])[0]
    paths["aligned"] = ~paths.incomplete&(paths.net==paths.relay_prediction)
    paths["usable"] = paths.aligned&(paths.firing==paths.relay_prediction)&(paths.target_prediction>0)
    target = pd.read_csv("docs/49zzei-summary.csv").set_index("root")
    paths["possible"] = target.loc[paths.target,"possible"].to_numpy()
    return d,q,paths.reset_index(drop=True)


if __name__=="__main__":
    d,q,p = audit()
    print(d.groupby(["scope","removed"]).agg(dict(fraction=["min","max"],residual=["min","max"],direction="first")))
    print(q.head(4).to_string(index=False))
    print(p.groupby(["silent","target_prediction"]).agg(dict(source="nunique",relay="nunique",target="size",
                                                              aligned="sum",usable="sum",incomplete="sum")))
    print(p[~p.silent].head(3).to_string(index=False))
    for k,x in [("sensitivity",d),("inhibition",q),("paths",p)]:
        x.to_csv("docs/49zzey-"+k+".csv",index=False)
