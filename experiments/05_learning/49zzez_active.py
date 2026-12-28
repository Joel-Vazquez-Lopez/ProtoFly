"""Anatomical group transfer into recipients active in the original bp contacts."""
from importlib import import_module

import numpy as np
import pandas as pd

ew = import_module("49zzew_regions")
et = import_module("49zzet_projection")


def selection(targets,active):
    with np.load("docs/49zzep-replay.npz") as f:
        ids = f["ids"]
        ev = np.split(f["events"],np.cumsum(f["lengths"])[:-1])
    idx = pd.Index(ids).get_indexer(targets)
    assert (idx>=0).all()
    counts = np.zeros((64,len(ids),10),int)
    for i,events in enumerate(ev):
        src,t = events.T
        m = t<9982
        np.add.at(counts[i],(src[m],(t[m]+18)//1000),1)
    x = counts[:,idx]
    np.testing.assert_array_equal(x.any((0,2)),active)
    keep = x[:16].any((0,2))
    z = x.reshape(4,2,8,len(targets),10)
    return keep,(z[:,0]-z[:,1]).reshape(32,len(targets),10)[:,keep]


def collect():
    targets,active,stages = et.project()
    keep,output = selection(targets,active)
    np.testing.assert_array_equal(stages[6][:,keep],output)
    return stages[5][:,keep]


def audit(total):
    ids,x,_,targets,active,_,_ = ew.ev.data()
    keep,output = selection(targets,active)
    assert total.shape==output.shape
    e = pd.read_csv("docs/49zzew-edges.csv")
    rows,perms = [],[]
    for region,g,part in ew.partition(e,ids,targets):
        m = np.isin(targets[keep],g.target)
        regional = ew.ev.project(part[keep][m],x)
        for stage,y in [("regional",regional),("total",total[:,m]),("output",output[:,m])]:
            scores,passes,p = et.er.score(et.er.gram(y))
            wins = (scores>0).sum(-1)
            rows.append([region,stage,m.sum(),*wins.ravel(),wins.min(),passes.sum(),p[0]])
            perms.append(p)
    d = pd.DataFrame(rows,columns="region stage n bp_dh bp_dj bs_dh bs_dj worst sets cosine".split())
    maximum = np.max(perms,axis=0)
    d["p"] = (maximum[None,:]>=d.cosine.to_numpy()[:,None]-1e-12).mean(1)
    d["passed"] = (d.sets==4)&(d.p<=.05)
    return d


if __name__=="__main__":
    total = collect()
    d = audit(total)
    print("active",total.shape[1],"empty",sum(d.n==0)//3)
    print(d.groupby("stage").passed.sum())
    print(d[d.passed].head(6).to_string(index=False))
    print(d[d.stage=="output"].sort_values(["worst","p","cosine","region"],
          ascending=[False,True,False,True]).head(4).to_string(index=False))
    np.savez_compressed("docs/49zzez-replay.npz",total=total)
    d.to_csv("docs/49zzez-summary.csv",index=False)
