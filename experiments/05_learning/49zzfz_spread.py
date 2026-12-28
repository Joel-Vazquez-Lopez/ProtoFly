"""Projected KC multiplier spread and actual continuation checks."""
from importlib import import_module

import numpy as np
import pandas as pd

fy = import_module("49zzfy_wiring")
scale = import_module("49zz_drive").scale


def masks():
    p = pd.read_csv("docs/49zzfy-plastic.csv")
    e = pd.read_csv("docs/49zzfy-edges.csv")
    pam,mb = fy.nodes()
    with np.load("docs/49zzfs-metrics.npz") as f:
        active = pam.root[f["actual"].any(0)]
    links = e[(e.signed!=0)&e.pam.isin(active)].groupby("target").pam.apply(set).to_dict()
    pairs = [(links.get(k,set()),links.get(m,set())) for k,m in zip(p.kc,p.mbon)]
    p["direct"] = [bool(b) for a,b in pairs]
    p["either"] = [bool(a|b) for a,b in pairs]
    p["shared"] = [bool(a&b) for a,b in pairs]
    return p.merge(mb[["root","cell_type","side"]],left_on="mbon",right_on="root",validate="many_to_one")


def continuations(d):
    for i,r in enumerate(d.itertuples()):
        if r.offset==3:
            continue
        arm = r.arm if r.offset!=-1 else None
        q = d[(d.history==r.history)&(d.offset==r.offset+1)]
        assert len(q)==(3 if arm is None else 1 if arm=="prefix" else 3)
        if arm is not None:
            q = q[q.arm==arm]
        assert len(q)==(3 if arm is None else 1)
        for j in q.index:
            yield i,j


def audit():
    p = masks()
    d = pd.read_csv("docs/49zzcs-results.csv")
    prior,final,sign = fy.traces()
    pre,post = scale(prior*4),scale(final*4)
    for x,y in [(prior,pre),(final,post)]:
        np.testing.assert_array_equal(y,1-.8*np.clip(40*x,0,1))
    follow = np.zeros(len(d),int)
    for i,j in continuations(d):
        np.testing.assert_array_equal(post[i],pre[j])
        follow[i] += 1
    assert follow.sum()==len(d)-8
    groups = p.groupby("index")
    multi = groups.cell_type.nunique().reindex(range(5068)).to_numpy()>1
    mixed = groups.direct.nunique().reindex(range(5068)).to_numpy()>1
    ix = p["index"].to_numpy()
    rows = []
    for i,delta in enumerate(post-pre):
        kc = abs(delta)>1e-12
        z = p[kc[ix]]
        rows.append([i,sign[i],follow[i],kc.sum(),(kc&multi).sum(),(kc&mixed).sum(),len(z),
                     (delta[ix]<-1e-12).sum(),(delta[ix]>1e-12).sum(),z.mbon.nunique(),
                     z[z.side=="left"].mbon.nunique(),z[z.side=="right"].mbon.nunique(),
                     (~z.either).sum(),(~z.shared).sum()])
    return pd.DataFrame(rows,columns="trial sign next kcs multi mixed pairs down up targets left right outside_either outside_shared".split())


if __name__=="__main__":
    s = audit()
    print(s.groupby(s.next>0).sum().to_string())
    print(s.min().to_dict(),s.max().to_dict())
    s.to_csv("docs/49zzfz-spread.csv",index=False)
