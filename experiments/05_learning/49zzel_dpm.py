"""Bilateral DPM arrival accounting in the intact contact recordings."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter

eb = import_module("49zzeb_fixed")
DPM = [720575940625934094,720575940620975696]


def collect():
    roots,u,v,w,ann,mb = eb.graph()
    ids = np.searchsorted(roots,DPM)
    np.testing.assert_array_equal(roots[ids],DPM)
    assert not np.intersect1d(ids,mb).size
    assert ann.cell_type.iloc[ids].tolist()==["DPM","DPM"]
    assert ann.side.iloc[ids].tolist()==["right","left"]
    assert (w[np.isin(u,ids)]>0).all()
    pam = pd.read_csv("docs/49zzeb-edges.csv")
    mask = np.isin(u,ids)&np.isin(roots[v],pam.target)
    assert set(zip(roots[u[mask]],roots[v[mask]],w[mask]))==set(map(tuple,pam[pam.source.isin(DPM)].to_numpy()))
    m = np.isin(v,ids)
    e = pd.DataFrame(dict(source=roots[u[m]],target=roots[v[m]],weight=w[m],
                          cell=ann.cell_type.iloc[u[m]].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[u[m]].fillna("untyped").to_numpy()))
    lookup = np.full(len(roots),-1)
    src = np.unique(u[m])
    lookup[src] = np.arange(len(src))
    events,spikes = [],[]
    for ix,c,t in eb.dx.dk.recordings():
        assert len(events)==np.ravel_multi_index(ix,(2,2,2,8))
        j = lookup[c]
        events.append(np.stack([j[j>=0],t[j>=0]],axis=1))
        spikes.append([np.bincount(c[mask],minlength=len(roots))[ids] for mask in (t<1000,t>=1000)])
    return e,dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))),spikes=np.array(spikes))


def audit(e,events,lengths,spikes):
    assert not e.duplicated(["target","source"]).any() and set(e.target)==set(DPM)
    assert len(lengths)==64 and lengths.sum()==len(events) and spikes.shape==(64,2,2)
    pam = pd.read_csv("docs/49zzeb-edges.csv")
    missing = pd.read_csv("docs/49zzek-targets.csv")
    outgoing = pam[pam.source.isin(DPM)].copy()
    outgoing["missing"] = outgoing.target.isin(missing.root)
    assert outgoing[outgoing.missing].target.nunique()==58 and (outgoing.weight>0).all()
    ids = np.unique(e.source)
    pos = pd.Index(ids).get_indexer(e.source)
    n = np.zeros((64,len(ids)),int)
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    steps = np.arange(1,9001)
    kernel = (a*(1-a**steps)/(1-a)-b*(1-b**steps)/(1-b))/27000
    impacts,rows = [],[]
    plan = pd.read_csv("docs/49zzea-effects.csv")
    for i,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        j,t = ev.T
        n[i] = np.bincount(j[t>=1000],minlength=len(ids))
        k = t+18-999
        use = (k>=0)&(k<9000)
        effect = np.bincount(j[use],weights=kernel[8999-k[use]],minlength=len(ids))
        impacts.append(effect[pos]*e.weight.to_numpy()*.275)
        for h,root in enumerate(DPM):
            mask = e.target.eq(root).to_numpy()
            w = np.zeros(len(ids))
            w[pos[mask]] = e.weight.to_numpy()[mask]*.275
            for window,start in [("contact",0),("late",999)]:
                ticks = t+18-start
                valid = (ticks>=0)&(ticks<9999-start)
                z = w[j[valid]]
                kicks = np.stack([np.bincount(ticks[valid],weights=r,minlength=9999-start)
                                  for r in (z.clip(min=0),z.clip(max=0))])
                plus,minus = lfilter([(a-b)/3],[1,-a-b,a*b],kicks)
                if start:
                    np.testing.assert_allclose((plus+minus).mean(),impacts[-1][mask].sum(),atol=1e-8)
                for mode,trace in [("signed",plus+minus),("positive",plus),("negative",minus)]:
                    hit = np.flatnonzero(trace>7)
                    rows.append([*plan.iloc[i,:4],root,window,mode,*spikes[i,:,h],bool(hit.size),
                                 (hit[0]+start+1)/10 if hit.size else np.nan,
                                 np.nan if hit.size else 7-trace.max(),np.nan if hit.size else trace.mean()])
    d = pd.DataFrame(rows,columns="tag run panel history root window mode early late crossed first_ms gap mean_mv".split())
    report = e.copy()
    report["response"] = eb.dx.classify(n.reshape(2,2,2,8,-1))[0][pos]
    y = np.stack(impacts).reshape(2,2,2,8,-1).mean(3)
    for k,tag in enumerate(["bp","bs"]):
        for r,run in enumerate(["dh","dj"]):
            for p,panel in enumerate(["c","d"]):
                report[tag+"_"+run+"_"+panel] = y[k,r,p]
    report = report.sort_values("source",ignore_index=True)
    report["rank"] = report.bp_dh_c.abs().groupby([report.target,np.sign(report.weight)]).rank(ascending=False,method="first")
    def reliable(z):
        return z.sum()>=7 and min(z[::2].sum(),z[1::2].sum())>=3
    summary = []
    for key,g in d.groupby(["root","window","mode","tag","run"]):
        c,t = [g[g.panel==panel].sort_values("history") for panel in ["LB3c","LB3d"]]
        delta = c.mean_mv.to_numpy()-t.mean_mv.to_numpy()
        valid = np.isfinite(delta).all() and key[1]=="late" and key[2]!="negative"
        summary.append([*key,c.crossed.sum(),t.crossed.sum(),reliable(c.crossed.to_numpy()) and reliable(~t.crossed.to_numpy()),
                        delta.mean() if valid else np.nan,valid and delta.mean()>=.1 and reliable(delta>0)])
    return d,report,outgoing.reset_index(drop=True),pd.DataFrame(summary,columns="root window mode tag run c d passed gain voltage_pass".split())


if __name__=="__main__":
    e,data = collect()
    d,z,o,s = audit(e,**data)
    print(o.groupby("source").agg(dict(target="size",missing="sum")))
    print(d.groupby(["root","window","mode"]).agg(dict(early="sum",late="sum",gap="min",crossed="sum")))
    print(s.groupby(["root","window","mode"]).agg(dict(c="sum",d="sum",passed="sum",gain="mean",voltage_pass="sum")))
    print(z[z["rank"]<=3].sort_values(["target","rank"]).iloc[:,:8].to_string(index=False))
    print("reliable inputs",sum(z.response!=0))
    for k,g in [("inputs",e),("trials",d),("sources",z),("outputs",o),("summary",s)]:
        g.to_csv("docs/49zzel-"+k+".csv",index=False)
    np.savez_compressed("docs/49zzel-replay.npz",**data)
