"""Paired continuation versus withdrawal after identical approaches."""
from importlib import import_module
import numpy as np
import pandas as pd

dp = import_module("49zzdp_core")
dn = dp.up.dn
BINS = [f"bin{j}" for j in range(10)]


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    stim = dp.stimulated(roots)
    core = np.isin(roots,pd.read_csv("docs/49zzdp-members.csv").root)
    assert stim.sum()==1497 and core.sum()==2262 and (stim&core).sum()==303
    ids = dn.targets()
    groups = {str(r):np.array([np.searchsorted(roots,r)]) for r in ids}
    groups.update(olfactory=stim,component=core,leaders=np.searchsorted(roots,ids[:4]),
                  pam=np.searchsorted(roots,ids[4:12]),cb=np.searchsorted(roots,ids[12:]))
    rows,controls = [],[]
    for tag in ["bp","bs"]:
        for h in range(8):
            name = f"49zz{tag}_LB3c_{h}.npz"
            with np.load(f"results/exp49zzdn_{name}") as f:
                pre = np.bincount(f["cells"],minlength=len(roots))
            for arm in ["on","off"]:
                with np.load(f"results/exp49zzdq_{arm}_{name}") as f:
                    if arm=="on":
                        pose,contact = f["pose"],f["contact"]
                    np.testing.assert_array_equal(pose,f["pose"])
                    np.testing.assert_array_equal(contact,f["contact"])
                    assert int(contact)>=0
                    controls.append([tag,h,arm,*f["rates"],*pose,int(contact)])
                    y = np.bincount(f["cells"].astype(int)*10+f["times"]//1000,minlength=10*len(roots)).reshape(-1,10)
                    for key,m in groups.items():
                        rows.append([tag,h,arm,key,pre[m].sum(),*y[m].sum(0)])
    return (pd.DataFrame(rows,columns=["tag","history","arm","group","before",*BINS]),
            pd.DataFrame(controls,columns="tag history arm dm1 dm4 common taste x y yaw up contact".split()))


def audit(d,c):
    assert len(c)==32 and not c.duplicated(["tag","history","arm"]).any()
    assert c.taste.eq(0).all()
    for col in ["dm1","dm4","common"]:
        assert c[col].ge(0).all() and c[col].gt(0).eq(c.arm=="on").all()
    assert (c.groupby(["tag","history"])[["x","y","yaw","up","contact"]].nunique()==1).all().all()
    ref = pd.read_csv("docs/49zzdn-events.csv").query("panel=='before'")
    ids = dn.targets()
    cols = ["before",*BINS]
    for key,m in [("leaders",ids[:4]),("pam",ids[4:12]),("cb",ids[12:])]:
        z = d[d.group.isin(map(str,m))].groupby(["tag","history","arm"])[cols].sum()
        pd.testing.assert_frame_equal(z,d[d.group==key].set_index(["tag","history","arm"])[cols].sort_index())
    def reliable(q):
        return q.sum()>=7 and min(q[::2].sum(),q[1::2].sum())>=3
    rows = []
    for (tag,key),g in d.groupby(["tag","group"]):
        on,off = [g[g.arm==a].sort_values("history") for a in ["on","off"]]
        for q in [on,off]:
            assert q.history.tolist()==list(range(8))
        b = on.before.to_numpy()
        np.testing.assert_array_equal(b,off.before)
        if key.isdigit():
            counts = ref[(ref.tag==tag)&(ref.root==int(key))].history.value_counts().reindex(range(8),fill_value=0)
            np.testing.assert_array_equal(b,counts)
        a,z = [q[BINS[5:]].sum(axis=1).to_numpy() for q in [on,off]]
        cont,persist,loss = (a>0)&(2*a>=b),(z>0)&(2*z>=b),2*z<a
        rows.append([tag,key,b.sum(),a.sum(),z.sum(),cont.sum(),persist.sum(),loss.sum(),
                     reliable(cont),reliable(persist),reliable(cont) and reliable(loss)])
    return pd.DataFrame(rows,columns="tag group before on off maintained retained lost control persistent dependent".split())


if __name__=="__main__":
    d,c = collect()
    s = audit(d,c)
    print(s.to_string(index=False))
    print(d[(d.arm=="off")&(~d.group.str.isdigit())].groupby("group")[BINS].sum().to_string())
    for name,g in [("bins",d),("controls",c),("summary",s)]:
        g.to_csv(f"docs/49zzdq-{name}.csv",index=False)
