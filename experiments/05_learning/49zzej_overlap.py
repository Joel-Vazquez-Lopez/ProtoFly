"""Intersect signed paths with excitation capacity and test the PAM05 control."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter

eh = import_module("49zzeh_convergence")


def overlap():
    paths = pd.read_csv("docs/49zzeb-paths.csv")
    pam = pd.read_csv("docs/49zzei-summary.csv")
    p = paths.merge(pam[["root","possible","both","actual"]],left_on="target",right_on="root",validate="many_to_one")
    assert len(p)==342
    p["aligned"] = ~p.incomplete&(p.net==p.relay_prediction)
    p["preferred"] = (p.target_prediction>0)&p.aligned&(p.w2>0)&p.possible&~p.both
    p["remaining"] = ~(p.possible|p.both|p.actual)
    rows = []
    for key in ["possible","both","actual","remaining"]:
        for side in ["left","right"]:
            for direction in [-1,1]:
                g = p[p[key]&(p.target_side==side)&(p.target_prediction==direction)]
                rows.append([key,side,direction,g.source.nunique(),g.relay.nunique(),len(g),g.target.nunique(),
                             g.incomplete.sum(),g.aligned.sum(),g.preferred.sum()])
    return p,pd.DataFrame(rows,columns="group side direction sources relays paths targets incomplete aligned preferred".split())


if __name__=="__main__":
    p,s = overlap()
    print(s.to_string(index=False))
    s.to_csv("docs/49zzej-overlap.csv",index=False)
    print(p[p.possible].head(6).to_string(index=False))


def inputs():
    pam = pd.read_csv("docs/49zzei-summary.csv")
    root, = pam[pam.both&~pam.actual].root
    assert root==720575940626135122
    edges = pd.read_csv("docs/49zzeb-edges.csv")
    return edges[edges.target==root].sort_values("source",ignore_index=True)


def collect():
    e = inputs()
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    ids = np.searchsorted(roots,e.source)
    np.testing.assert_array_equal(roots[ids],e.source)
    events = []
    for ix,c,t in eh.ef.ea.dz.dx.dk.recordings():
        assert np.ravel_multi_index(ix,(2,2,2,8))==len(events)
        mask = np.isin(c,ids)&(t>=981)
        events.append(np.stack([np.searchsorted(ids,c[mask]),t[mask]],axis=1))
    return dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def audit(events,lengths):
    e = inputs()
    nodes = pd.read_csv("docs/49zzeb-nodes.csv").set_index("root")
    e["cell"] = nodes.loc[e.source,"cell"].to_numpy()
    e["side"] = nodes.loc[e.source,"side"].to_numpy()
    with np.load("docs/49zzeb-replay.npz") as f:
        ref = f["x"].reshape(64,-1)[:,nodes.index.get_indexer(e.source)]
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    assert len(lengths)==64 and lengths.sum()==len(events)
    kicks = np.zeros((64,len(e),9000))
    for i,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        j,t = ev.T
        np.testing.assert_array_equal(np.bincount(j[t>=1000],minlength=len(e)),ref[i])
        m = t<9981
        np.add.at(kicks[i],(j[m],t[m]-981),e.weight.to_numpy()[j[m]]*.275)
    v = lfilter([(a-b)/3],[1,-a-b,a*b],kicks)
    e["effect"] = v[:16].mean((0,2))
    top = e[e.weight<0].sort_values(["effect","source"]).head(3)
    signed = v.sum(1)
    positive = v[:,(e.weight>0).to_numpy()].sum(1)
    modes = dict(positive=positive,signed=signed)
    for i in top.index:
        modes[str(e.source[i])] = signed-v[:,i]
    rows = []
    def reliable(z):
        return z.sum()>=7 and min(z[::2].sum(),z[1::2].sum())>=3
    for (tag,run),g in eh.ef.schedule().groupby(["tag","run"]):
        c,t = [g[g.panel==panel].sort_values("history").index for panel in ["LB3c","LB3d"]]
        for mode,trace in modes.items():
            hits,other = [(trace[m]>7).any(1) for m in (c,t)]
            lost = [(positive[m]>7).any(1)&~(trace[m]>7).any(1) for m in (c,t)]
            rows.append([tag,run,mode,hits.sum(),other.sum(),*map(np.sum,lost),all(map(reliable,lost)),
                         reliable(hits) and reliable(~other)])
    return e,pd.DataFrame(rows,columns="tag run mode c d lost_c lost_d suppressed selective".split())


if __name__=="__main__" and not p.preferred.any():
    data = collect()
    e,s = audit(**data)
    print(e[e.weight<0].nsmallest(3,"effect").to_string(index=False))
    print(s.groupby("mode")[["c","d","suppressed","selective"]].sum())
    np.savez_compressed("docs/49zzej-replay.npz",**data)
    e.to_csv("docs/49zzej-edges.csv",index=False)
    s.to_csv("docs/49zzej-summary.csv",index=False)
