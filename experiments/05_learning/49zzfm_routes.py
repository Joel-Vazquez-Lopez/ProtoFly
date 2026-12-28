"""Ordered excitatory routes from right CB0499 to PAM."""
from importlib import import_module

import numpy as np
import pandas as pd

fk = import_module("49zzfk_timing")
eb = import_module("49zzeb_fixed")


def collect():
    roots,u,v,w,ann,_ = eb.graph()
    pam = pd.read_csv("docs/49zzbp-pam.csv").root.unique()
    assert len(pam)==307
    bn = import_module("49zzbn_balanced")
    stim = np.concatenate([bn.subtype_roots(k) for k in eb.dx.dk.PANELS])
    start = np.searchsorted(roots,fk.RIGHT)
    assert roots[start]==fk.RIGHT
    middle = ~np.isin(roots,np.r_[pam,stim,fk.RIGHT])
    out = v[(u==start)&(w>0)&middle[v]]
    end = np.isin(roots[v],pam)&(w>0)
    pred = np.unique(u[end&middle[u]])
    use = end|(u==start)|(np.isin(u,out)&np.isin(v,pred))
    m = use&(w>0)&(middle[u]|(u==start))&(middle[v]|end)&(u!=v)
    e = pd.DataFrame(dict(source=roots[u[m]],target=roots[v[m]],weight=w[m]))
    ids = np.unique(np.r_[start,u[m],v[m]])
    n = pd.DataFrame(dict(root=roots[ids],cell=ann.cell_type.iloc[ids].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[ids].fillna("untyped").to_numpy(),pam=np.isin(roots[ids],pam)))
    index = np.full(len(roots),-1)
    index[ids] = np.arange(len(ids))
    events = []
    for ix,c,t in fk.fj.recordings():
        assert np.ravel_multi_index(ix,(16,2,2))==len(events)
        j = index[c]
        keep = (j>=0)&(t<10000)
        events.append(np.stack([j[keep],t[keep]],axis=1).astype(np.int32))
    return n,e,dict(events=np.concatenate(events),lengths=np.array(list(map(len,events))))


def audit(n,e,events,lengths):
    assert (e.weight>0).all() and len(lengths)==64 and lengths.sum()==len(events)
    assert not e.duplicated(["source","target"]).any()
    pos = pd.Index(n.root)
    ends = set(n[n.pam].root)
    links = e.groupby("source").target.apply(list).to_dict()
    paths = []
    def visit(path):
        if path[-1] in ends:
            paths.append(path)
        elif len(path)<4:
            for dest in links.get(path[-1],[]):
                if dest not in path:
                    visit(path+[dest])
    visit([fk.RIGHT])
    needed = {pos.get_loc(r) for path in paths for r in path}
    runs = []
    for ev in np.split(events,np.cumsum(lengths)[:-1]):
        j,t = ev.T
        assert (np.diff(t)>=0).all()
        runs.append({i:t[j==i] for i in needed})
    rows = []
    for path in paths:
        ids = pos.get_indexer(path)
        reached = []
        for run in runs:
            tick = -19
            for stage,i in enumerate(ids):
                train = run[i]
                k = np.searchsorted(train,tick+19)
                if k==len(train):
                    break
                tick = int(train[k])
            else:
                stage = len(ids)
            reached.append(stage)
        r = np.array(reached).reshape(2,8,2,2)
        hit = r[:,:,:,0]==len(ids)
        ok = all(fk.fj.reliable(x.astype(int)) for x in hit.transpose(0,2,1).reshape(4,8))
        fp = (r[:,:,:,1]==len(ids)).sum()
        controls = sum(len(run[ids[-1]])>0 for run in runs[1::2])
        rows.append(["/".join(map(str,path)),"/".join(n.cell.iloc[ids]),len(path)-1,path[-1],
                     n.side.iloc[ids[-1]],*(int((r[:,:,:,0]==i).sum()) if i<len(path) else 0 for i in range(4)),
                     *hit.sum(1).ravel(),fp,controls,ok and fp==0,ok and fp==0 and controls==0])
    return pd.DataFrame(rows,columns="path cells depth root side miss_source miss_first miss_second miss_third co_A co_B cs_A cs_B false_chains control_spikes ordered selective".split())


if __name__=="__main__":
    n,e,data = collect()
    d = audit(n,e,**data)
    for name,q in [("nodes",n),("edges",e),("paths",d)]:
        q.to_csv("docs/49zzfm-"+name+".csv",index=False)
    np.savez_compressed("docs/49zzfm-replay.npz",**data)
    print(d.groupby(["depth","side"]).agg({"path":"size","root":"nunique","ordered":"sum","selective":"sum"}))
    print(d.iloc[:,5:15].sum())
