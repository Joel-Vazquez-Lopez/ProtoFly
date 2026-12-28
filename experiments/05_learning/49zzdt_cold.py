"""Audit matched cold starts and extended withdrawal trials."""
from importlib import import_module
import numpy as np
import pandas as pd

dr = import_module("49zzdr_refractory")
BINS = [f"bin{i}" for i in range(30)]


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    ids = np.searchsorted(roots,dr.dq.dn.targets())
    groups = {str(roots[i]):np.array([i]) for i in ids}
    groups.update(olfactory=np.flatnonzero(dr.dq.dp.stimulated(roots)),
                  component=np.flatnonzero(np.isin(roots,pd.read_csv("docs/49zzdp-members.csv").root)),
                  leaders=ids[:4],pam=ids[4:12],cb=ids[12:],bpn=dr.bpn_ids(roots),brain=np.arange(len(roots)))
    rows,controls = [],[]
    for tag in ["bp","bs"]:
        for h in range(8):
            name = f"49zz{tag}_LB3c_{h}.npz"
            with np.load(f"results/exp49zzdt_cold_{name}") as r,np.load(f"results/exp49zzds_no-walk-restored_{name}") as q:
                for key in ["pose","contact","rates"]:
                    np.testing.assert_array_equal(r[key],q[key])
                assert (r["rates"]==0).all()
                t,c = r["times"],r["cells"]
                same = np.array_equal(t[t<10000],q["times"]) and np.array_equal(c[t<10000],q["cells"])
                controls.append([tag,h,*r["settings"],int(r["cold_count"]),same])
                y = np.bincount(c.astype(int)*30+t//1000,minlength=30*len(roots)).reshape(-1,30)
                last = np.full(len(roots),-1)
                np.maximum.at(last,c,t)
                for key,m in groups.items():
                    rows.append([tag,h,key,last[m].max(),*y[m].sum(0)])
    return (pd.DataFrame(rows,columns=["tag","history","group","last_tick",*BINS]),
            pd.DataFrame(controls,columns="tag history bpn zeros_before zeros_after rate cold same".split()))


def audit(d,c):
    assert len(c)==16 and not c.duplicated(["tag","history"]).any()
    assert c.bpn.eq(32).all() and c.zeros_before.eq(1541).all()
    assert (c[["zeros_after","rate","cold"]]==0).all().all()
    ref = pd.read_csv("docs/49zzds-bins.csv").query("arm=='no-walk-restored'")
    keys = ["tag","history","group"]
    a = d.set_index(keys).sort_index()
    b = ref.set_index(keys).sort_index()
    pd.testing.assert_index_equal(a.index,b.index)
    assert a.last_tick.between(-1,29999).all()
    for j,key in enumerate(BINS):
        assert a.loc[a.last_tick//1000==j,key].gt(0).all()
        assert a.loc[a.last_tick<1000*j,key].eq(0).all()
    ids = dr.dq.dn.targets()
    for key,m in [("leaders",ids[:4]),("pam",ids[4:12]),("cb",ids[12:])]:
        z = d[d.group.isin(map(str,m))].groupby(["tag","history"])[BINS].sum()
        pd.testing.assert_frame_equal(z,a.xs(key,level="group")[BINS])
    for r in c[c.same].itertuples():
        pd.testing.assert_frame_equal(a.loc[(r.tag,r.history),BINS[:10]],b.loc[(r.tag,r.history),BINS[:10]])
    def reliable(q):
        return q.sum()>=7 and min(q[::2].sum(),q[1::2].sum())>=3
    rows = []
    for (tag,key),g in a.groupby(level=["tag","group"]):
        q = b.loc[g.index]
        base = q.before.to_numpy()
        original = q[BINS[5:10]].sum(axis=1).to_numpy()
        first = g[BINS[5:10]].sum(axis=1).to_numpy()
        last = g[BINS[25:]].sum(axis=1).to_numpy()
        ok = (first>0)&(last>0)&(2*first>=base)&(2*last>=base)
        loss = 2*first<original
        rows.append([tag,key,base.sum(),original.sum(),first.sum(),last.sum(),ok.sum(),loss.sum(),
                     reliable(ok),reliable(loss)])
    return pd.DataFrame(rows,columns="tag group before original first last retained lost persistent dependent".split())


if __name__=="__main__":
    d,c = collect()
    s = audit(d,c)
    print(c.groupby("tag").same.sum())
    print(s[s.group.isin(map(str,dr.dq.dn.targets()[:4]))|~s.group.str.isdigit()].to_string(index=False))
    print(d.groupby("group").last_tick.max())
    for name,g in [("bins",d),("controls",c),("summary",s)]:
        g.to_csv(f"docs/49zzdt-{name}.csv",index=False)
