"""Recorded incoming PAM activity at the actual plastic targets."""
from importlib import import_module

import numpy as np
import pandas as pd

fz = import_module("49zzfz_spread")
fs = import_module("49zzfs_silence")


def collect():
    pam,_ = fz.fy.nodes()
    events = []
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    pos = pd.Index(pam.root)
    n = pd.read_csv("docs/49zzfn-nodes.csv")
    with np.load("docs/49zzfn-replay.npz") as f:
        for ev in np.split(f["events"],np.cumsum(f["lengths"])[:-1]):
            j,t = ev.T
            src = pos.get_indexer(n.root.to_numpy()[j])
            events.append(np.stack([src[src>=0],t[src>=0]],axis=1))
    for k,p,h,c,t in fs.fd.recordings():
        if k>=4:
            assert len(events)==64+((k-4)*8+h)*3+p
            src = pos.get_indexer(roots[c])
            events.append(np.stack([src[src>=0],t[src>=0]],axis=1))
    return dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def audit(events,lengths):
    pam,mb = fz.fy.nodes()
    assert len(lengths)==112 and lengths.sum()==len(events)
    counts = np.zeros((112,3,len(pam)),int)
    for k,ev in enumerate(np.split(events,np.cumsum(lengths)[:-1])):
        j,t = ev.T
        for a,m in enumerate([t<10000,t+18<10000,(t+18>=1000)&(t+18<10000)]):
            counts[k,a] = np.bincount(j[m],minlength=len(pam))
    with np.load("docs/49zzfs-metrics.npz") as f:
        np.testing.assert_array_equal(counts[:,0],f["actual"])
    p = fz.masks()
    e = pd.read_csv("docs/49zzfy-edges.csv")
    e = e[e.target.isin(mb.root)]
    w = e.pivot(index="pam",columns="target",values="signed").reindex(index=pam.root,columns=mb.root).fillna(0).to_numpy()
    assert (w>=0).all()
    with np.load("docs/49zzcs-replay.npz") as f:
        loss = (f["obs"].sum(1)*(1-fz.scale(4*f["traces"]))).sum(0)
    mb["reduction"] = np.bincount(pd.Index(mb.root).get_indexer(p.mbon),
                                    weights=loss[p["index"]]*p.weight,minlength=len(mb))
    mb["partners"] = (w>0).sum(0)
    mb["active"] = (w[counts[:,0].any(0)]>0).sum(0)
    mb = mb[["root","cell_type","side","reduction","partners","active"]].copy()
    fraction = []
    for window,arrivals in zip(["full","late"],[counts[:,1]@w,counts[:,2]@w]):
        q = fs.panels(arrivals)
        for group,x in q.items():
            mb[window+"_"+group] = x.sum(0)
            for side,z in mb.groupby("side"):
                fraction.append([window,group,side,z.reduction[x[:,z.index].any(0)].sum()/z.reduction.sum()])
        diff = np.concatenate([q[k+"_c"]-q[k+"_d"] for k in ["A","B","full"]]+[q["full_c"]-q["omit"]]).reshape(8,8,30)
        for label,s in [("increase",1),("decrease",-1)]:
            mb[window+"_"+label] = fs.reliable(s*diff>0)&((s*diff).mean(1)>0).all(0)
    order = []
    covered = np.zeros(len(mb),bool)
    for rank in range(1,6):
        gain = (w>0)@(mb.reduction.to_numpy()*~covered)
        i = np.lexsort((pam.root.to_numpy(),-gain))[0]
        if gain[i]==0:
            break
        covered |= w[i]>0
        r = pam.iloc[i]
        order.append([rank,r.root,r.cell,r.side,counts[:,0,i].sum(),gain[i],
                      *[z.reduction[covered[z.index]].sum()/z.reduction.sum() for _,z in mb.groupby("side")]])
    return (mb.sort_values(["side","reduction","root"],ascending=[True,False,True],ignore_index=True),
            pd.DataFrame(fraction,columns="window group side fraction".split()),
            pd.DataFrame(order,columns="rank root cell side spikes added left right".split()))


if __name__=="__main__":
    data = collect()
    d,s,g = audit(**data)
    print(d.groupby("side").head(3).iloc[:,:6].to_string(index=False))
    print(d.filter(regex="increase|decrease").sum())
    print(s.groupby(["window","side"]).fraction.agg(["min","max"]))
    print(g.to_string(index=False))
    for name,q in [("targets",d),("coverage",s),("order",g)]:
        q.to_csv("docs/49zzgb-"+name+".csv",index=False)
    np.savez_compressed("docs/49zzgb-replay.npz",**data)
