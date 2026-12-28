"""Signed route contrasts from the two CB0573 sources."""
from importlib import import_module

import numpy as np
import pandas as pd

fm = import_module("49zzfm_routes")
fj = fm.fk.fj
CB = fj.ff.CB


def collect():
    roots,u,v,w,ann,_ = fm.eb.graph()
    pam = pd.read_csv("docs/49zzbp-pam.csv").root.unique()
    bn = import_module("49zzbn_balanced")
    stim = np.concatenate([bn.subtype_roots(k) for k in fm.eb.dx.dk.PANELS])
    start = np.searchsorted(roots,CB)
    assert len(pam)==307 and list(roots[start])==CB
    middle = ~np.isin(roots,np.r_[pam,stim,CB])
    first = np.isin(u,start)
    end = np.isin(roots[v],pam)
    out = v[first&middle[v]]
    pred = np.unique(u[end&middle[u]])
    use = end|first|(np.isin(u,out)&np.isin(v,pred))
    m = use&(middle[u]|first)&(middle[v]|end)&(u!=v)
    e = pd.DataFrame(dict(source=roots[u[m]],target=roots[v[m]],weight=w[m]))
    ids = np.unique(np.r_[start,u[m],v[m],np.searchsorted(roots,pam)])
    n = pd.DataFrame(dict(root=roots[ids],cell=ann.cell_type.iloc[ids].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[ids].fillna("untyped").to_numpy(),pam=np.isin(roots[ids],pam)))
    index = np.full(len(roots),-1)
    index[ids] = np.arange(len(ids))
    events = []
    for ix,c,t in fj.recordings():
        assert np.ravel_multi_index(ix,(16,2,2))==len(events)
        j = index[c]
        keep = (j>=0)&(t<10000)
        events.append(np.stack([j[keep],t[keep]],axis=1).astype(np.int32))
    return n,e,dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def gate(x):
    return all(fj.reliable(a.astype(int)) for a in x.transpose(0,2,1).reshape(4,8))


def audit(n,e,events,lengths):
    assert n.pam.sum()==307 and len(lengths)==64 and lengths.sum()==len(events)
    assert (e.weight!=0).all() and not e.duplicated(["source","target"]).any()
    pos = pd.Index(n.root)
    starts = pos.get_indexer(CB)
    assert (starts>=0).all() and n.cell.iloc[starts].eq("CB0573").all()
    links = {}
    for a,b,w in e.itertuples(index=False,name=None):
        links.setdefault(pos.get_loc(a),[]).append((pos.get_loc(b),int(np.sign(w))))
    runs = []
    for ev in np.split(events,np.cumsum(lengths)[:-1]):
        j,t = ev.T
        assert (np.diff(t)>=0).all() and (t>=0).all()
        trains = {}
        for i,tick in ev:
            trains.setdefault(int(i),[]).append(int(tick))
        runs.append(trains)
    counts = np.array([np.bincount(j[:,0],minlength=len(n)) for j in np.split(events,np.cumsum(lengths)[:-1])])
    x = counts.reshape(2,8,2,2,-1)
    with np.load("docs/49zzff-replay.npz") as f:
        np.testing.assert_array_equal(counts[:,starts],f["counts"][:,4:8,3,3:5].reshape(64,2))
    diff = x[:,:,:,0]-x[:,:,:,1]
    passed = {s:[gate(s*d) for d in np.moveaxis(diff,-1,0)] for s in [-1,1]}
    silent = counts.sum(0)==0
    rows = []
    def visit(path,signs):
        if not n.pam.iat[path[-1]]:
            if len(signs)<3:
                for dest,s in links.get(path[-1],[]):
                    if dest not in path:
                        visit(path+[dest],signs+[s])
            return
        expected = np.cumprod([1]+signs)
        stop = next((k for k,i in enumerate(path) if not passed[expected[k]][i]),len(path))
        ordered = False
        hits = -1
        if min(signs)>0:
            chains = []
            for run in runs:
                tick = -19
                for i in path:
                    tick = next((t for t in run.get(i,[]) if t>tick+18),10000)
                chains.append(tick<10000)
            z = np.array(chains).reshape(2,8,2,2)
            hits = z[:,:,:,0].sum()
            ordered = gate(z[:,:,:,0]) and not z[:,:,:,1].any()
        ok = stop==len(path)
        rows.append(["/".join(str(n.root.iat[i]) for i in path),"/".join(n.cell.iloc[path]),
                     n.side.iat[path[0]],n.side.iat[path[-1]],len(signs),"".join("+" if s>0 else "-" for s in signs),
                     n.root.iat[path[-1]],stop if not ok else -1,not ok and silent[path[stop]],
                     hits,ordered,ok,ok and expected[-1]>0 and (min(signs)<0 or ordered)])
    for i in starts:
        visit([i],[])
    d = pd.DataFrame(rows,columns="path cells source target depth signs root fail silent chains ordered consistent candidate".split())
    s = d.groupby(["source","target","depth","signs"]).agg(paths=("path","size"),targets=("root","nunique"),
              ordered=("ordered","sum"),consistent=("consistent","sum"),candidate=("candidate","sum")).reset_index()
    return d,s


if __name__=="__main__":
    n,e,data = collect()
    d,s = audit(n,e,**data)
    for name,q in [("nodes",n),("edges",e),("paths",d),("summary",s)]:
        q.to_csv("docs/49zzfn-"+name+".csv",index=False)
    np.savez_compressed("docs/49zzfn-replay.npz",**data)
    print(s.to_string(index=False))
    print(d.groupby(["source","fail","silent"]).size())
