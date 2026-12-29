"""Reconstruct fixed and plastic contact inputs to active LHAD1b5 parents."""
from importlib import import_module

import numpy as np
import pandas as pd

gy = import_module("49zzgy_lhad")
scale = import_module("49zz_drive").scale


def read(key):
    return pd.read_csv("docs/49zz"+key+".csv")


def targets():
    return read("gy-sources").query("active>0").source.to_numpy()


def collect(posts):
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    m = np.isin(v,np.searchsorted(roots,posts))&(w!=0)
    e = pd.DataFrame(dict(source=roots[u[m]],target=roots[v[m]],weight=w[m],
                          cell=ann.cell_type.iloc[u[m]].fillna("untyped").to_numpy(),
                          side=ann.side.iloc[u[m]].fillna("untyped").to_numpy()))
    idx = np.searchsorted(roots,np.union1d(e.source,posts))
    counts = np.zeros((112,len(idx)),np.int32)
    for i,c,t in gy.fs.recordings():
        counts[i] = np.bincount(c[t+19<10000],minlength=len(roots))[idx]
    return e,counts


def factors():
    rows = []
    for tag in ["co","cs"]:
        d = read(tag+"-results")
        with np.load("docs/49zz"+tag+"-replay.npz") as f:
            for h in range(8):
                x = f["traces"][(d.history==h)&(d.offset==0)]
                assert len(x)==3 and (x==x[0]).all()
                rows.append(x[0])
    x = np.concatenate([np.repeat(rows,k,axis=0) for k in (4,3)])
    factor = 5*scale(x*4)
    np.testing.assert_allclose(factor,5-4*np.clip(40*x,0,1))
    return factor


def contributions(e,counts,posts):
    ids = np.union1d(e.source,posts)
    assert counts.shape==(112,len(ids)) and set(e.target)==set(posts)
    assert not e.duplicated(["source","target"]).any()
    p = read("fy-plastic").rename(columns={"kc":"source","mbon":"target"})
    links = e.merge(p,on=["source","target"],how="left",validate="1:1",suffixes=("","_ref"))
    mask = links["index"].notna()
    assert mask.sum()==p.target.isin(posts).sum()
    assert (links.weight[mask]==links.weight_ref[mask]).all()
    z = counts[:,np.searchsorted(ids,e.source)]*e.weight.to_numpy(dtype=float)
    if mask.any():
        z[:,mask] *= factors()[:,links.loc[mask,"index"].astype(int)]
    return z,mask.to_numpy(),counts[:,np.searchsorted(ids,posts)]


def summarize(e,z,plastic,out,posts):
    s = pd.concat([e,gy.score(z)],axis=1)
    s["plastic"] = plastic
    frames = []
    for i,root in enumerate(posts):
        idx = e.target==root
        a = z[:,idx]
        pos,neg = a.clip(min=0).sum(1),a.clip(max=0).sum(1)
        np.testing.assert_allclose(pos+neg,a.sum(1),atol=1e-8)
        x = np.stack([pos,neg,z[:,idx&plastic].sum(1),a.sum(1),out[:,i]],axis=1)
        q = gy.score(x)
        q.insert(0,"measure",["positive","negative","plastic","net","output"])
        q.insert(0,"target",root)
        frames.append(q)
    return s,pd.concat(frames,ignore_index=True)


def audit(e,counts):
    posts = targets()
    z,m,out = contributions(e,counts,posts)
    assert m.sum()==1355
    with np.load("docs/49zzgy-replay.npz") as f:
        ref = [np.bincount(ev[:,0],minlength=len(f["ids"]))[np.searchsorted(f["ids"],posts)]
               for ev in gy.split(f["events"],f["lengths"])]
    np.testing.assert_array_equal(out,ref)
    return summarize(e,z,m,out,posts)


def run(tag,posts,check):
    e,counts = collect(posts)
    s,g = check(e,counts)
    print(len(s),s.active.gt(0).sum(),s.increase.sum(),s.decrease.sum())
    print(s[s.increase|s.decrease].iloc[:10,:8].to_string(index=False))
    print(g[g.increase|g.decrease].iloc[:10,:5].to_string(index=False))
    for key,d in zip(["edges","sources","summary"],[e,s,g]):
        d.to_csv("docs/49zz"+tag+"-"+key+".csv",index=False)
    np.savez_compressed("docs/49zz"+tag+"-replay.npz",counts=counts)


if __name__=="__main__":
    run("gz",targets(),audit)
