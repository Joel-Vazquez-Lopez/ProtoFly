"""Decompose the two-hop sensory imbalance by intermediate."""
from importlib import import_module

import numpy as np
import pandas as pd

fg = import_module("49zzfg_routing")
fd = fg.ff.fd


def routes():
    p = pd.read_csv("docs/49zzfg-paths.csv")
    p = p[(p.target==fg.TARGETS[0])&~p.excluded].copy()
    ids = pd.Index(sorted(p.relay.unique()))
    weights = np.zeros((2,12,len(ids)),int)
    for i,panel in enumerate(fd.PANELS[:2]):
        src = fg.ff.bn.subtype_roots(panel)
        g = p[p.source.isin(src)]
        np.add.at(weights[i],(pd.Index(src).get_indexer(g.source),ids.get_indexer(g.relay)),g.w1*g.w2)
    d = p.drop_duplicates("relay").set_index("relay").loc[ids,["cell","side"]].reset_index(names="relay")
    for i,panel in enumerate(["c","d"]):
        for j,part in enumerate(["A","B"]):
            d[panel+part] = weights[i,j::2].sum(0)
    d["delta"] = d.cA-d.cB
    d["fraction"] = d.delta/d.delta.sum()
    return d.sort_values(["delta","relay"],ascending=[False,True]),weights[0]


def collect():
    d,_ = routes()
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    ids = np.searchsorted(roots,d.relay.head(3))
    np.testing.assert_array_equal(roots[ids],d.relay.head(3))
    n = np.full((6,3,8,2,3),-1,int)
    for k,p,h,c,t in fd.recordings():
        for j,ms in enumerate([100,1000]):
            n[k,p,h,j] = np.bincount(c[t<ms*10],minlength=len(roots))[ids]
    return n


def audit(n):
    d,w = routes()
    ref = pd.read_csv("docs/49zzfg-summary.csv")
    ref = ref[(ref.target==fg.TARGETS[0])&(ref.panel=="LB3c")&(ref.metric=="paths")]
    np.testing.assert_array_equal([d.cA.sum(),d.cB.sum()],ref[["A","B"]].iloc[0])
    with np.load("docs/49zzff-replay.npz") as f:
        x = f["counts"]
    assert n.shape==(6,3,8,2,3) and (n[:,:2]>=0).all() and (n[4:,2]>=0).all()
    rows = []
    for j,ms in enumerate([100,1000]):
        for k,tag in enumerate(["co","cs"]):
            a,b = [x[k*8:k*8+8,i,j*3,5:17]@w for i in [4,6]]
            expected = ref[(ref.ms==ms)&(ref.tag==tag)].iloc[0]
            np.testing.assert_allclose([a.sum(1).mean(),b.sum(1).mean()],[expected.mean_a,expected.mean_b])
            delta = (a-b).mean(0)
            d[tag+"_"+str(ms)] = delta[d.index]/delta.sum()
        for k,tag in enumerate(fd.TAGS):
            for i,root in enumerate(d.relay.head(3)):
                c,t,o = n[k,:,:,j,i]
                diff = c-t
                hit = diff>0
                valid = diff.mean()>=1 and hit.sum()>=7 and min(hit[::2].sum(),hit[1::2].sum())>=3
                rows.append([root,tag,ms,c.mean(),t.mean(),o.mean() if k>=4 else np.nan,hit.sum(),hit[::2].sum(),
                             hit[1::2].sum(),valid and (k<4 or c.mean()>o.mean())])
    return d.reset_index(drop=True),pd.DataFrame(rows,columns="relay tag ms c d omit wins even odd passed".split())


if __name__=="__main__":
    n = collect()
    d,s = audit(n)
    print(d.head(5).to_string(index=False))
    print(d.tail(3).to_string(index=False))
    print(d.iloc[:3,-5:].sum())
    print(s.groupby(["relay","ms"]).passed.sum())
    d.to_csv("docs/49zzfh-routes.csv",index=False)
    s.to_csv("docs/49zzfh-summary.csv",index=False)
    np.savez_compressed("docs/49zzfh-replay.npz",n=n)
