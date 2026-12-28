"""Measured CB0546 afferents and conditional timing calculations."""
from importlib import import_module
import numpy as np
import pandas as pd

dx = import_module("49zzdx_afferents")
da = import_module("49zzda_exclusion")
ROOT = 720575940627113544


def collect():
    roots,u,v,w,ann,_,_ = dx.graph()
    idx = np.searchsorted(roots,ROOT)
    m = v==idx
    pre,weight = u[m],w[m]
    assert len(np.unique(pre))==len(pre)
    edges = pd.DataFrame(dict(source=roots[pre],weight=weight,cell=ann.cell_type.iloc[pre].fillna("untyped").to_numpy(),
                              side=ann.side.iloc[pre].fillna("untyped").to_numpy()))
    counts = np.zeros((2,2,2,8,len(pre)),int)
    target = np.zeros((2,2,2,8,2),int)
    ticks = []
    lookup = np.full(len(roots),-1)
    lookup[pre] = np.arange(len(pre))
    for ix,c,t in dx.dk.recordings():
        k = lookup[c]
        keep = k>=0
        counts[ix] = np.bincount(k[keep&(t>=1000)],minlength=len(pre))
        target[ix] = [(c[t<1000]==idx).sum(),(c[t>=1000]==idx).sum()]
        ticks.append(np.stack([k[keep],t[keep]],axis=1))
    return edges,dict(counts=counts,target=target,events=np.concatenate(ticks),
                      lengths=np.array(list(map(len,ticks))))


def audit(edges,counts,target,events,lengths,archive="49zzdy"):
    paths = pd.read_csv("docs/49zzdy-paths.csv")
    ids = paths[paths.joint].source.unique()
    pair = edges.source.isin(ids).to_numpy()
    assert len(ids)==pair.sum()==2 and edges.cell[pair].eq("CB0542").all()
    assert (dx.classify(counts)[0][pair]==1).all()
    assert not target[...,1].any()
    weights = edges.weight.to_numpy()
    n = pd.read_csv(f"docs/{archive}-nodes.csv")
    j = pd.Index(n[n.mid].root).get_loc(ROOT)
    with np.load(f"docs/{archive}-replay.npz") as f:
        np.testing.assert_array_equal(counts@weights,f["net"][...,j])
    rows = []
    assert len(lengths)==64 and lengths.sum()==len(events)
    for ix,ev in zip(np.ndindex(2,2,2,8),np.split(events,np.cumsum(lengths)[:-1])):
        k,i,j,h = ix
        label = [dx.dk.TAGS[k],dx.dk.RUNS[i],dx.dk.PANELS[j],h]
        src,t = ev.T
        np.testing.assert_array_equal(np.bincount(src[t>=1000],minlength=len(edges)),counts[ix])
        amount = counts[ix]*weights
        inputs = [amount[pair].sum(),amount.clip(min=0).sum(),amount.clip(max=0).sum()]
        for mode,mask in [("pair",pair[src]),("positive",weights[src]>0),("signed",np.ones(len(src),bool))]:
            arrivals = t+18
            use = mask&(arrivals<9999)
            kicks = np.bincount(arrivals[use],weights=weights[src[use]]*.275,minlength=9999)
            trace = da.replay(-52,0,kicks)
            hit = np.flatnonzero(trace>-45)
            rows.append([*label,target[ix][0],*inputs,mode,bool(hit.size),
                         (hit[0]+1)/10 if hit.size else np.nan,np.nan if hit.size else -45-trace.max()])
    return pd.DataFrame(rows,columns="tag run panel history early pair positive negative mode crossed first_ms gap".split())


if __name__=="__main__":
    e,a = collect()
    d = audit(e,**a)
    g = d[d["mode"]=="positive"].groupby(["tag","run","panel"])
    print(g[["pair","positive","negative"]].mean().to_string())
    print(d.groupby(["tag","run","panel","mode"]).crossed.sum().unstack())
    print(d.groupby(["panel","mode"]).gap.min(),"early",a["target"][...,0].sum())
    z = a["counts"][:,:,0].mean((0,1,2))*e.weight
    print(e.assign(drive=z).nlargest(5,"drive").to_string(index=False))
    print(e.assign(drive=z).nsmallest(4,"drive").to_string(index=False))
    e.to_csv("docs/49zzdz-edges.csv",index=False)
    d.to_csv("docs/49zzdz-results.csv",index=False)
    np.savez_compressed("docs/49zzdz-replay.npz",**a)
