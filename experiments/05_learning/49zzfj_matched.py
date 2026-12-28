"""Weighted relay emissions from the same A/B contacts in each history."""
from importlib import import_module

import numpy as np
import pandas as pd

fi = import_module("49zzfi_reduced")
ff = fi.fh.fg.ff


def recordings():
    for i,q in enumerate(ff.seeds().itertuples()):
        with np.load(f"results/exp49zzfj_{q.tag}_{q.history}.npz") as r:
            assert r["seed"]==q.seed
            for j in range(4):
                yield (i,j//2,j%2),r[f"c{j}"],r[f"t{j}"]


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    e = fi.edges()
    ids = np.searchsorted(roots,[*e.relay,fi.TARGET])
    np.testing.assert_array_equal(roots[ids],[*e.relay,fi.TARGET])
    n = np.zeros((16,2,2,2,len(ids)),int)
    for ix,c,t in recordings():
        for j,limit in enumerate([1000,10000]):
            n[ix+(j,)] = np.bincount(c[t<limit],minlength=len(roots))[ids]
    return n


def reliable(diff):
    ok = diff>0
    return diff.mean()>0 and ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3


def audit(n):
    e = fi.edges()
    assert n.shape==(16,2,2,2,len(e)+1) and (n>=0).all() and (n[:,:,:,1]>=n[:,:,:,0]).all()
    with np.load("docs/49zzff-replay.npz") as f:
        ref = f["counts"][:,4:8][:,:,[0,3],2].reshape(16,2,2,2)
    np.testing.assert_array_equal(n[..., -1],ref)
    z = n[...,:-1]*e.w2.to_numpy()
    values = {str(r):z[...,i] for i,r in enumerate(e.relay)}
    values.update(trio=z[...,:3].sum(-1),all=z.sum(-1),CB0480=ref)
    rows = []
    for k,tag in enumerate(["co","cs"]):
        for j,ms in enumerate([100,1000]):
            total = values["all"][k*8:k*8+8,:,0,j]
            diff = (total[:,0]-total[:,1]).mean()
            for group,data in values.items():
                a,b = data[k*8:k*8+8,:,:,j].transpose(1,2,0)
                c,d = a[0],b[0]
                delta = c-d
                fraction = delta.mean()/diff if diff>0 and group!="CB0480" else np.nan
                rows.append([tag,ms,group,c.mean(),d.mean(),delta.mean(),fraction,(delta>0).sum(),
                             (delta[::2]>0).sum(),(delta[1::2]>0).sum(),reliable(delta),
                             reliable(a[0]-a[1]),reliable(b[0]-b[1])])
    return pd.DataFrame(rows,columns="tag ms group A B difference fraction wins even odd imbalance taste_A taste_B".split())


if __name__=="__main__":
    n = collect()
    d = audit(n)
    print(d[d.group.isin(["all","trio","CB0480",str(fi.edges().relay.iloc[0])])].to_string(index=False))
    for k,q in d.groupby(["tag","ms"]):
        print(k,q[~q.group.isin(["trio","all","CB0480"])].nlargest(3,"difference")[["group","fraction"]].values.tolist())
    d.to_csv("docs/49zzfj-summary.csv",index=False)
    np.savez_compressed("docs/49zzfj-replay.npz",n=n)
