"""Observed half-panel spiking through positive relays to left CB0480."""
from importlib import import_module

import numpy as np
import pandas as pd

fh = import_module("49zzfh_relays")
TARGET = fh.fg.TARGETS[0]


def edges():
    r = pd.read_csv("docs/49zzfh-routes.csv")
    p = pd.read_csv("docs/49zzfg-paths.csv")
    w = p[(p.target==TARGET)&~p.excluded][["relay","w2"]].drop_duplicates()
    assert w.relay.is_unique
    return r[["relay","cell","side"]].merge(w,on="relay",validate="one_to_one")


def collect():
    e = edges()
    roots,u,v,w,_,_ = import_module("49zzeb_fixed").graph()
    m = (roots[v]==TARGET)&np.isin(roots[u],e.relay)
    assert set(zip(roots[u[m]],w[m]))==set(zip(e.relay,e.w2))
    ids = np.searchsorted(roots,[*e.relay,TARGET])
    n = np.zeros((2,8,2,len(ids)),int)
    for i,panel in enumerate(fh.fd.PANELS[:2]):
        for h in range(8):
            with np.load(f"results/exp49zzbv_{panel}_{h}.npz") as r:
                n[i,h,0] = r["early"][0,ids]
                n[i,h,1] = r["whole"][0,ids]+n[i,h,0]
    return n


def audit(n):
    e = edges()
    ref = pd.read_csv("docs/49zzfe-counts.csv").sort_values(["panel","history"])
    np.testing.assert_array_equal(n[:,:,0,-1].ravel(),ref.left_480)
    np.testing.assert_array_equal(n[:,:,1,-1].ravel(),ref.left_480+ref.late_480)
    assert (e.w2>0).all() and (n[:,:,1]>=n[:,:,0]).all()
    sel = np.arange(8)//2%2==0
    rows = []
    for j,ms in enumerate([100,1000]):
        weighted = n[:,:,j,:-1]*e.w2.to_numpy()
        total = weighted[0].sum(-1)
        difference = total[sel].mean()-total[~sel].mean()
        for key,idx in [(str(root),[k]) for k,root in enumerate(e.relay)]+[("trio",range(3)),("all",range(len(e)))]:
            c,t = weighted[:,:,idx].sum(-1)
            a,b = c[sel],c[~sel]
            hits = c>t
            passed = (c-t).mean()>=1 and hits.sum()>=7 and min(hits[::2].sum(),hits[1::2].sum(),
                    hits[sel].sum(),hits[~sel].sum())>=3
            wins = (a[:,None]>b).sum()
            rows.append([key,ms,a.mean(),b.mean(),t.mean(),hits.sum(),passed,wins,
                         wins>=14 and a.mean()>=1.5*b.mean() and a.mean()>b.mean(),
                         (a.mean()-b.mean())/difference if difference>0 else np.nan])
    return pd.DataFrame(rows,columns="group ms A B other hits selective wins imbalance fraction".split())


if __name__=="__main__":
    n = collect()
    d = audit(n)
    print(d[d.group.isin([*edges().relay.head(3).astype(str),"trio","all"])].to_string(index=False))
    d.to_csv("docs/49zzfi-summary.csv",index=False)
    np.savez_compressed("docs/49zzfi-replay.npz",n=n)
