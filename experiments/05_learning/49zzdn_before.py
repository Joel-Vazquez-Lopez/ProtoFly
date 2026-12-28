"""Matched pre-contact and contact firing of dominant input sources."""
from importlib import import_module
import numpy as np
import pandas as pd

di = import_module("49zzdi_onset")
dh = di.dh


def targets():
    with np.load("docs/49zzdm-replay.npz") as f:
        src = f["sources"]
    with np.load("docs/49zzdk-replay.npz") as f:
        pam = f["roots"]
    return np.r_[src,pam,di.CB]


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    ids = targets()
    rows,walks = [],[]
    for tag in dh.TAGS:
        for h in range(8):
            for panel in dh.PANELS:
                name = f"49zz{tag}_{panel}_{h}"
                with np.load(f"results/exp49zzdn_{name}.npz") as r:
                    if panel=="LB3c":
                        t,c,ms = r["times"],r["cells"],int(r["walk_ms"])
                        walks.append([tag,h,ms])
                        m = np.isin(roots[c],ids)
                        rows.append(pd.DataFrame(dict(tag=tag,history=h,panel="before",tick=t[m],root=roots[c[m]])))
                    else:
                        np.testing.assert_array_equal(t,r["times"])
                        np.testing.assert_array_equal(c,r["cells"])
                        assert ms==r["walk_ms"]
                with np.load(f"results/exp49zzdh_{name}.npz") as r:
                    tick,root = r["times"],roots[r["cells"]]
                    keep = np.isin(root,ids)&(tick<5000)
                    rows.append(pd.DataFrame(dict(tag=tag,history=h,panel=panel,tick=tick[keep],root=root[keep])))
    return pd.concat(rows,ignore_index=True),pd.DataFrame(walks,columns=["tag","history","ms"])


def audit(d,walks):
    ids = targets()
    assert len(walks)==16 and not walks.duplicated(["tag","history"]).any()
    assert d.tick.between(-5000,4999).all() and (d.tick.lt(0)==d.panel.eq("before")).all()
    assert not d.duplicated().any() and d.root.isin(ids).all()
    x = np.zeros((2,3,8,len(ids)),int)
    idx = tuple(pd.Index(values).get_indexer(d[key]) for key,values in
                zip(["tag","panel","history","root"],[dh.TAGS,["before",*dh.PANELS],range(8),ids]))
    assert all((i>=0).all() for i in idx)
    np.add.at(x,idx,1)
    for name,part,key in [("dm",slice(0,4),"x"),("dk",slice(4,12),"counts")]:
        with np.load(f"docs/49zz{name}-replay.npz") as f:
            np.testing.assert_array_equal(x[:,1:,:,part],f[key][:,0,:,:,:,:5].sum(-1))
    cb = pd.read_csv("docs/49zzdi-events.csv").query("not sensor and tick<5000")
    keys = ["tag","history","panel","tick","root"]
    pd.testing.assert_frame_equal(cb[keys].sort_values(keys,ignore_index=True),
        d[d.root.isin(di.CB)&d.tick.ge(0)].sort_values(keys,ignore_index=True))
    def reliable(z):
        return (z>0).sum()>=7 and min((z[::2]>0).sum(),(z[1::2]>0).sum())>=3
    rows = []
    for k,tag in enumerate(dh.TAGS):
        for j,root in enumerate(ids):
            b,c,e = x[k,:,:,j]
            rows.append([tag,root,b.sum(),c.sum(),e.sum(),(b>0).sum(),reliable(b),
                         reliable(b) and b.mean()>=.5*c.mean(),
                         reliable(c-b) and (c-b).mean()>=1,reliable(e-b) and (e-b).mean()>=1])
    return pd.DataFrame(rows,columns="tag root before sugar other active ongoing strong recruited_c recruited_d".split())


if __name__=="__main__":
    d,w = collect()
    s = audit(d,w)
    print(w.ms.min(),s.to_string(index=False))
    for k,g in [("events",d),("walks",w),("summary",s)]:
        g.to_csv(f"docs/49zzdn-{k}.csv",index=False)
