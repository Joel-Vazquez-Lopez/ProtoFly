"""Cross-cohort arrival timing at CB0631."""
from importlib import import_module

import numpy as np
import pandas as pd

fo = import_module("49zzfo_convergence")
TARGET = 720575940638663221
AN = 720575940655014049
RIGHT = 720575940634900855


def inputs():
    n = pd.read_csv("docs/49zzfo-nodes.csv")
    e = pd.read_csv("docs/49zzfo-edges.csv").query("target==@TARGET")
    return n,e


def collect():
    n,e = inputs()
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    ids = np.searchsorted(roots,e.source)
    np.testing.assert_array_equal(roots[ids],e.source)
    lookup = np.full(len(roots),-1)
    lookup[ids] = np.arange(len(ids))
    bins = np.zeros((64,10,len(ids)),int)
    for ix,c,t in fo.fn.fj.recordings():
        k = np.ravel_multi_index(ix,(16,2,2))
        assert not (roots[c]==TARGET).any()
        j = lookup[c]
        b = (t.astype(int)+18)//1000
        mask = (j>=0)&(b<10)
        np.add.at(bins[k],(b[mask],j[mask]),1)
    return bins


def audit(bins):
    n,e = inputs()
    ids = pd.Index(n.root).get_indexer(e.source)
    with np.load("docs/49zzfo-replay.npz") as f:
        np.testing.assert_array_equal(bins.sum(1),f["counts"][:,1,ids])
        np.testing.assert_array_equal(bins[:,0],f["counts"][:,0,ids])
    x = (bins*e.weight.to_numpy()).reshape(2,8,2,2,10,-1)
    d = x[:,:,:,0]-x[:,:,:,1]
    y = d.sum(-1)
    wins = (y[0]>0).sum(0).min(0)
    means = y[0].mean(0).min(0)
    best = np.lexsort((np.arange(10),-means,-wins))[0]
    rows = []
    total = y.sum(-1)
    def score(key,q,selected=False):
        rows.append([key,selected,*q.mean(1).ravel(),*(q>0).sum(1).ravel(),
                     *[all(fo.fn.fj.reliable(col) for col in a.T) for a in q],
                     fo.fn.gate(-q),int(((total<=0)&(q>0)).sum()),int(((total>0)&(q<=0)).sum())])
    for k in range(10):
        score(f"bin{k}",y[...,k],k==best)
    score("late",y[...,1:].sum(-1))
    score("total",total)
    trio = e.source.isin(fo.fn.CB+[RIGHT]).to_numpy()
    an = e.source.to_numpy()==AN
    family = n.cell.iloc[ids].to_numpy()=="AN_GNG_30"
    assert trio.sum()==3 and an.sum()==1 and family[an].all()
    for key,m in dict(trio=trio,remaining=~trio,AN=an,without_AN=~an,without_type=~family).items():
        score(key,d[...,m].sum((-2,-1)))
    return pd.DataFrame(rows,columns="group selected co_A co_B cs_A cs_B wins_co_A wins_co_B wins_cs_A wins_cs_B co cs negative rescued lost".split())


if __name__=="__main__":
    bins = collect()
    s = audit(bins)
    print(s.to_string(index=False))
    s.to_csv("docs/49zzfp-summary.csv",index=False)
    np.savez_compressed("docs/49zzfp-replay.npz",bins=bins)
