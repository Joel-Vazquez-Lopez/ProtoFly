"""Structural routing of the alternating receptor halves to three detectors."""
from importlib import import_module

import numpy as np
import pandas as pd

ff = import_module("49zzff_dose")
TARGETS = [ff.fd.leaders().source.iloc[2],*ff.CB]


def collect():
    roots,u,v,w,ann,mb = import_module("49zzeb_fixed").graph()
    sources = np.array([ff.bn.subtype_roots(p) for p in ff.fd.PANELS[:2]]).ravel()
    src,dst = np.searchsorted(roots,sources),np.searchsorted(roots,TARGETS)
    np.testing.assert_array_equal(roots[src],sources)
    np.testing.assert_array_equal(roots[dst],TARGETS)
    np.testing.assert_array_equal(ann.cell_type.iloc[src],np.repeat(["LB3c","LB3d"],12))
    np.testing.assert_array_equal(ann.side.iloc[src],np.tile(np.repeat(["left","right"],6),2))
    np.testing.assert_array_equal(ann.cell_type.iloc[dst],["CB0480","CB0573","CB0573"])
    a = np.isin(u,src)
    b = np.isin(v,dst)
    direct = pd.DataFrame(dict(source=roots[u[a&b]],target=roots[v[a&b]],weight=w[a&b]))
    pre = a&(w>0)&~np.isin(v,np.r_[src,dst])
    post = b&(w>0)
    first = pd.DataFrame(dict(source=roots[u[pre]],relay=roots[v[pre]],w1=w[pre]))
    last = pd.DataFrame(dict(relay=roots[u[post]],target=roots[v[post]],w2=w[post]))
    paths = first.merge(last,on="relay")
    paths["excluded"] = paths.relay.isin(roots[mb])
    paths["cell"] = paths.relay.map(ann.cell_type).fillna("untyped")
    paths["side"] = paths.relay.map(ann.side).fillna("untyped")
    return direct,paths


def audit(direct,paths):
    p = paths[~paths.excluded].copy()
    p["weight"] = p.w1*p.w2
    assert (p.weight>0).all() and not p.duplicated(["source","relay","target"]).any()
    with np.load("docs/49zzff-replay.npz") as f:
        x = f["counts"]
    rows,trials = [],[]
    for i,panel in enumerate(ff.fd.PANELS[:2]):
        src = ff.bn.subtype_roots(panel)
        for j,target in enumerate(TARGETS):
            q = p[p.target==target].groupby("source")
            w = direct[direct.target==target].set_index("source").weight.reindex(src,fill_value=0).to_numpy()
            y = q.weight.sum().reindex(src,fill_value=0).to_numpy()
            n = q.relay.nunique().reindex(src,fill_value=0).to_numpy()
            for r,root in enumerate(src):
                rows.append([panel,root,["left","right"][r//6],r%6+1,"AB"[r%2],target,w[r],y[r],n[r]])
            for step in [0,3]:
                for label,weights in [("sensory",np.ones(12)),("direct",w.clip(min=0)),("paths",y),("spikes",None)]:
                    a,b = [x[:,4+i+2*part,step] for part in [0,1]]
                    if weights is None:
                        va,vb = a[:,2+j],b[:,2+j]
                        sa = sb = np.nan
                    else:
                        sa,sb = weights[::2].sum(),weights[1::2].sum()
                        va,vb = [z[:,5+i*12:17+i*12]@weights for z in [a,b]]
                    for k,tag in enumerate(["co","cs"]):
                        c,d = [z[8*k:8*k+8] for z in [va,vb]]
                        hit = c>d
                        passed = hit.sum()>=7 and min(hit[::2].sum(),hit[1::2].sum())>=3 and c.mean()>d.mean()
                        trials.append([panel,target,ff.fd.DURATIONS[step],label,tag,sa,sb,sa>0 and sa>=1.5*sb,
                                       c.mean(),d.mean(),c.mean()/d.mean() if d.mean() else np.nan,
                                       hit.sum(),hit[::2].sum(),hit[1::2].sum(),passed])
    return (pd.DataFrame(rows,columns="panel source side rank subset target direct paths intermediates".split()),
            pd.DataFrame(trials,columns="panel target ms metric tag A B structural mean_a mean_b ratio wins even odd passed".split()))


if __name__=="__main__":
    e,p = collect()
    d,s = audit(e,p)
    print("direct",len(e),"paths",len(p),"excluded",p[p.excluded].relay.nunique())
    print(s[(s.target==TARGETS[0])&(s.panel=="LB3c")].to_string(index=False))
    print(d.groupby(["panel","target","subset"])[["direct","paths"]].sum())
    for k,q in [("direct",e),("paths",p),("sources",d),("summary",s)]:
        q.to_csv("docs/49zzfg-"+k+".csv",index=False)
