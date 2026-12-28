"""Full taste versus omission, with joint sign swaps across endpoints."""
from importlib import import_module

import numpy as np
import pandas as pd

fs = import_module("49zzfs_silence")


def contrast(d,adjust):
    q = d.reshape(2,8,-1)
    def wins(x):
        return fs.reliable(x>0)&(x.mean(1)>0).all(0)
    direction = wins(q).astype(int)-wins(-q).astype(int)
    p = np.ones(d.shape[1])
    if adjust:
        scale = np.sqrt((d*d).mean(0))
        ok = scale>0
        z = d[:,ok]/scale[ok]
        signs = 1-2*((np.arange(256)[:,None]>>np.arange(8))&1)
        a,b = (signs@x/8 for x in np.split(z,2))
        def statistic(x,y):
            return np.maximum(0,np.maximum(np.minimum(x,y),np.minimum(-x,-y)))
        obs = statistic(a[0],b[0])
        null = np.concatenate([statistic(x,b).max(1) for x in a])
        assert len(null)==65536 and null[0]==obs.max()
        p[ok] = 1-np.searchsorted(np.sort(null),obs-1e-12)/len(null)
    return direction,p


def audit(peak,drive,actual):
    pam = pd.read_csv("docs/49zzfs-cells.csv")
    np.testing.assert_allclose(drive/.275,np.rint(drive/.275),atol=1e-7,rtol=0)
    rows,overlap = [],[]
    for metric,x,cut in [("input",np.rint(drive/.275),0),("peak",np.round(peak,10),7),("output",actual,0)]:
        c,d,o = x[64:].reshape(16,3,-1).transpose(1,0,2)
        q = pam[["root","side","cell","silent"]].copy()
        q["metric"] = metric
        for label,y in [("c",c),("d",d),("o",o)]:
            q[label] = (y>cut).sum(0)
        for label,y in [("cd",c-d),("co",c-o),("do",d-o)]:
            q[label],p = contrast(y,label!="do")
            q[label+"_mean"] = y.mean(0)
            if label!="do":
                q[label+"_p"] = p
        q["strict"] = (q.cd!=0)&(q.cd==q.co)
        q["confirmed"] = q.strict&(q.cd_p<=.05/6)&(q.co_p<=.05/6)
        rows.append(q)
        for (u,v,w),g in q.groupby([q.c>0,q.d>0,q.o>0]):
            overlap.append([metric,u,v,w,len(g),g.silent.sum()])
    return pd.concat(rows,ignore_index=True),pd.DataFrame(overlap,columns="metric LB3c LB3d omission cells silent".split())


if __name__=="__main__":
    with np.load("docs/49zzfs-metrics.npz") as f:
        d,s = audit(**f)
    print(s.to_string(index=False))
    print(d.groupby("metric")[["strict","confirmed"]].sum())
    print(d.groupby("metric")[["cd","co","do"]].agg(lambda x:(x!=0).sum()))
    print(d.query("metric=='peak' and silent and (c+d+o)>0").iloc[:,:8].to_string(index=False))
    d.to_csv("docs/49zzft-scores.csv",index=False)
    s.to_csv("docs/49zzft-overlap.csv",index=False)
