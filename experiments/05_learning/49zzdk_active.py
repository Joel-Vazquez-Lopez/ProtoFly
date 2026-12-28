"""Aggregate signed spike input to the original eight active PAM roots."""
import numpy as np
import pandas as pd
from importlib import import_module

TAGS = ["bp","bs"]
PANELS = ["LB3c","LB3d"]
RUNS = ["dh","dj"]


def graph():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    targets = np.unique(pd.read_csv("docs/49zzdh-events.csv").root)
    assert len(targets)==8
    ids = np.searchsorted(roots,targets)
    np.testing.assert_array_equal(roots[ids],targets)
    keep = np.isin(v,ids)&(w!=0)
    with np.load("results/exp49j.npz") as f:
        keep &= ~np.isin(u,f["sources"])
    return roots,ids,u[keep],np.searchsorted(ids,v[keep]),w[keep],ann


def recordings():
    for k,tag in enumerate(TAGS):
        for i,run in enumerate(RUNS):
            for j,panel in enumerate(PANELS):
                for h in range(8):
                    with np.load(f"results/exp49zz{run}_49zz{tag}_{panel}_{h}.npz") as r:
                        yield (k,i,j,h),r["cells"],r["times"]


def collect():
    roots,ids,pre,post,w,_ = graph()
    x = np.zeros((2,2,2,8,8,10))
    counts = np.zeros_like(x)
    for idx,c,t in recordings():
        activity = np.bincount(c.astype(int)*10+t//1000,minlength=10*len(roots)).reshape(-1,10)
        np.add.at(x[idx],post,w[:,None]*activity[pre])
        counts[idx] = activity[ids]
    return dict(x=x,counts=counts,roots=roots[ids])


def audit(x,counts,roots):
    pam = pd.read_csv("docs/49zzbp-pam.csv").root.unique()
    ref = pd.read_csv("docs/49zzcu-inputs.csv").set_index(["tag","panel","history","root"])
    active = np.unique(pd.read_csv("docs/49zzdh-events.csv").root)
    np.testing.assert_array_equal(roots,active)
    for i,run in enumerate(RUNS):
        d = pd.read_csv(f"docs/49zz{run}-events.csv")
        d = d[d.root.isin(pam)]
        for k,tag in enumerate(TAGS):
            for j,panel in enumerate(PANELS):
                g = d[(d.tag==tag)&(d.panel==panel)&d.root.isin(roots)]
                values = np.zeros((8,8,10))
                np.add.at(values,(g.history.to_numpy(),np.searchsorted(roots,g.root),g.tick.to_numpy()//1000),1)
                np.testing.assert_array_equal(values,counts[k,i,j])
                if i==0:
                    idx = pd.MultiIndex.from_product([[tag],[panel],range(8),roots])
                    np.testing.assert_allclose(x[k,i,j,:,:,1:].sum(-1).ravel(),ref.loc[idx,"net"],rtol=0,atol=1e-8)
    return np.setdiff1d(d.root.unique(),roots)


def score(x,roots):
    x = np.concatenate([x,x.sum(axis=-1,keepdims=True)],axis=-1)
    rows = []
    for ri,root in enumerate(roots):
        for j in range(11):
            a = x[:,:,:,:,ri,j]
            noise = np.abs(a[:,0]-a[:,1]).mean(axis=(1,2))
            for direction in [1,-1]:
                delta = direction*(a[:,:,0]-a[:,:,1])
                for k,tag in enumerate(TAGS):
                    for i,run in enumerate(RUNS):
                        v = delta[k,i]
                        even,odd = (v[::2]>0).sum(),(v[1::2]>0).sum()
                        passed = v.mean()>0 and even+odd>=7 and min(even,odd)>=3
                        rows.append([root,j*100 if j<10 else -1,direction,tag,run,v.mean(),even,odd,
                                     noise[k],passed,passed and v.mean()>noise[k]])
    return pd.DataFrame(rows,columns="root start direction tag run mean even odd noise consistent passed".split())


if __name__=="__main__":
    data = collect()
    print("new roots",audit(**data))
    d = score(data["x"],data["roots"])
    cols = ["root","start","direction"]
    print(d.groupby(["tag","run"])[["consistent","passed"]].sum())
    print(d.groupby(cols)[["consistent","passed"]].all().sum())
    print(d.groupby(cols).consistent.sum().value_counts())
    d.to_csv("docs/49zzdk-summary.csv",index=False)
    np.savez_compressed("docs/49zzdk-replay.npz",**data)
