"""Separate native starting state, excitation and inhibition in silent PAM cells."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter

ef = import_module("49zzef_live")
targets = ef.ea.targets()[1:]


def edges():
    e = pd.read_csv("docs/49zzeb-edges.csv")
    return e[e.target.isin(targets)].reset_index(drop=True)


def collect():
    sources = np.unique(edges().source)
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    lookup = np.full(len(roots),-1)
    ids = np.searchsorted(roots,sources)
    np.testing.assert_array_equal(roots[ids],sources)
    lookup[ids] = np.arange(len(ids))
    events = []
    for ix,c,t in ef.ea.dz.dx.dk.recordings():
        assert np.ravel_multi_index(ix,(2,2,2,8))==len(events)
        j = lookup[c]
        m = j>=0
        events.append(np.stack([j[m],t[m]],axis=1))
    return dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def audit(events,lengths):
    e = edges()
    sources = np.unique(e.source)
    pos = pd.Index(sources).get_indexer(e.source)
    nodes = pd.read_csv("docs/49zzeb-nodes.csv").set_index("root")
    with np.load("docs/49zzeb-replay.npz") as f:
        x = f["x"].reshape(64,-1)[:,nodes.index.get_indexer(sources)]
    with np.load("docs/49zzea-replay.npz") as f:
        assert not f["spikes"][:,1:].any()
        v = f["v"][:,1:,999:]+52
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    c = (a-b)/3
    steps = np.arange(1,9001)
    kernel = (a*(1-a**steps)/(1-a)-b*(1-b**steps)/(1-b))/27000
    labels = ef.schedule()
    rows,weights = [],[]
    assert len(lengths)==64 and lengths.sum()==len(events)
    for i,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        src,t = ev.T
        np.testing.assert_array_equal(np.bincount(src[t>=1000],minlength=len(sources)),x[i])
        ticks = t+18-999
        keep = (ticks>=0)&(ticks<9000)
        ticks,src = ticks[keep],src[keep]
        value = np.bincount(src,weights=kernel[8999-ticks],minlength=len(sources))
        impact = value[pos]*e.weight.to_numpy()*.275
        weights.append(impact)
        for j,root in enumerate(targets):
            w = np.zeros(len(sources))
            m = e.target.eq(root).to_numpy()
            w[pos[m]] = e.weight.to_numpy()[m]*.275
            arrivals = w[src]
            kicks = np.stack([np.bincount(ticks,weights=z,minlength=9000)
                              for z in [arrivals.clip(min=0),arrivals.clip(max=0)]])
            plus,minus = lfilter([c],[1,-a-b,a*b],kicks)
            g = (v[i,j,1]-a*v[i,j,0])/c-kicks[:,0].sum()
            initial = v[i,j,0]*a**steps+g*(a**steps-b**steps)/3
            signed = initial+plus+minus
            error = abs(signed-v[i,j,1:]).max()
            assert error<=1e-6,(i,root,error)
            np.testing.assert_allclose(impact[m].sum(),(plus+minus).mean(),atol=1e-8)
            for mode,trace in [("native",signed),("no_negative",initial+plus),("positive",plus)]:
                rows.append([*labels.iloc[i,:4],root,mode,error,initial.mean(),plus.mean(),minus.mean(),
                             7-trace.max(),bool((trace>7).any())])
    d = pd.DataFrame(rows,columns="tag run panel history root mode error state positive negative gap crossed".split())
    z = np.stack(weights).reshape(2,2,2,8,-1).mean(3)
    e["cell"] = nodes.loc[e.source,"cell"].to_numpy()
    e["side"] = nodes.loc[e.source,"side"].to_numpy()
    for k,tag in enumerate(["bp","bs"]):
        for r,run in enumerate(["dh","dj"]):
            e[tag+"_"+run] = z[k,r,0]
    e["sign"] = np.sign(e.weight)
    e = e.sort_values("source",ignore_index=True)
    e["rank"] = e.bp_dh.abs().groupby([e.target,e.sign]).rank(ascending=False,method="first")
    rows = []
    for key,g in d.groupby(["root","mode","tag","run"]):
        p,q = g.pivot(index="panel",columns="history",values="crossed").loc[["LB3c","LB3d"]].to_numpy()
        valid = all(y.sum()>=7 and min(y[::2].sum(),y[1::2].sum())>=3 for y in [p,~q])
        rows.append([*key,p.sum(),q.sum(),valid])
    return d,e,pd.DataFrame(rows,columns="root mode tag run c d passed".split())


if __name__=="__main__":
    data = collect()
    d,e,s = audit(**data)
    print("error",d.error.max())
    print(d.groupby(["root","mode"]).agg(dict(gap="min",crossed="sum",positive="mean",negative="mean")).to_string())
    print(e[(e["rank"]==1)&(e.bp_dh!=0)].to_string(index=False))
    for k,t in [("trials",d),("sources",e),("summary",s)]:
        t.to_csv(f"docs/49zzeh-{k}.csv",index=False)
    np.savez_compressed("docs/49zzeh-replay.npz",**data)
