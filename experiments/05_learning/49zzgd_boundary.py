"""Signed effective arrivals into silent PAM afferents."""
from importlib import import_module

import numpy as np
import pandas as pd

fs = import_module("49zzfs_silence")


def collect():
    z = pd.read_csv("docs/49zzgc-inputs.csv")
    p = pd.read_csv("docs/49zzfy-plastic.csv")
    with np.load("results/exp49j.npz") as f:
        roots,u,v,w = (f[k] for k in ["roots","pre","post","signed"])
        cut = np.isin(roots[u],[720575940622161366,720575940620541099])&np.isin(v,f["walking"])
        assert cut.sum()==4
    m = np.isin(roots[v],z.source)&~cut&(w!=0)
    e = pd.DataFrame(dict(source=roots[u[m]],relay=roots[v[m]],weight=w[m]))
    assert not len(e.merge(p,left_on=["source","relay"],right_on=["kc","mbon"]))
    ids = np.unique(e.source)
    idx = np.searchsorted(roots,ids)
    counts = np.zeros((112,len(ids)),np.int32)
    for i,c,t in fs.recordings():
        counts[i] = np.bincount(c[t+19<10000],minlength=len(roots))[idx]
    return e,counts


def contrasts(x):
    q = fs.panels(x)
    return np.concatenate([q[g+"_c"]-q[g+"_d"] for g in ["A","B","full"]]+[q["full_c"]-q["omit"]]).reshape(8,8,-1)


def gates(x):
    return fs.reliable(x>0)&(x.mean(1)>0).all(0)


def audit(e,counts):
    z = pd.read_csv("docs/49zzgc-inputs.csv")
    f = pd.read_csv("docs/49zzfv-edges.csv")
    cols = ["source","relay","weight"]
    ref = f[f.target.isin(z[z.eligible].source)].rename(columns={"target":"relay"})
    def ordered(q):
        return q.sort_values(cols,ignore_index=True)
    pd.testing.assert_frame_equal(ordered(ref),ordered(e[e.relay.isin(ref.relay)]),check_dtype=False)
    ids = pd.Index(np.unique(e.source))
    assert counts.shape==(112,len(ids))
    with np.load("docs/49zzfv-replay.npz") as a:
        pre = pd.Index(np.unique(f.source))
        selected = np.unique(ref.source)
        ix = pre.get_indexer(selected)
        for k,ev in enumerate(np.split(a["events"],np.cumsum(a["lengths"])[:-1])):
            np.testing.assert_array_equal(np.bincount(ev[:,0],minlength=len(pre))[ix],counts[k,ids.get_indexer(selected)])
    bn = import_module("49zzbn_balanced")
    stim = np.r_[bn.subtype_roots("LB3c"),bn.subtype_roots("LB3d")]
    cb = fs.fj.ff.CB
    assert ids.isin(cb).sum()==2 and gates(contrasts(counts[:,ids.get_indexer(cb)])).all()
    q = e.copy()
    x = contrasts(counts[:,ids.get_indexer(q.source)])*q.weight.to_numpy()
    q["stim"] = q.source.isin(stim)
    q["up"] = gates(x)&~q.stim
    q["down"] = gates(-x)&~q.stim
    q["floor"] = x.mean(1).min(0)
    rows = []
    for r in z.itertuples():
        m = q.relay==r.source
        total = x[:,:,m].sum(2,keepdims=True)
        pos = x[:,:,m&q.up].sum(2)
        rest = total[:,:,0]-pos
        rows.append([r.target,r.source,r.cell,m.sum(),q.up[m].sum(),q.down[m].sum(),
                     gates(total)[0],gates(-total)[0],pos.mean(),rest.mean(),total.mean(),(total>0).sum()])
    s = pd.DataFrame(rows,columns="target relay cell inputs up down net_up net_down positive_mean remainder_mean total_mean wins".split())
    top = q[q.up].merge(s[["target","relay"]],on="relay").sort_values(
        ["target","floor","source","relay"],ascending=[True,False,True,True]).drop_duplicates("target")
    return q,s,top.reset_index(drop=True)


if __name__=="__main__":
    e,counts = collect()
    q,s,top = audit(e,counts)
    print(s.to_string(index=False))
    print(top.to_string(index=False))
    for label,a in [("edges",e),("scores",q),("relays",s),("leaders",top)]:
        a.to_csv("docs/49zzgd-"+label+".csv",index=False)
    np.savez_compressed("docs/49zzgd-replay.npz",counts=counts)
