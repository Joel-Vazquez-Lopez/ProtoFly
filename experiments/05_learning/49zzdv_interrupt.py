"""One-second interruption of recurrent input to four leading PAM sources."""
from importlib import import_module
import numpy as np
import pandas as pd

dr = import_module("49zzdr_refractory")


def component(corrected=False):
    if corrected:
        ids = pd.read_csv("docs/49zzec-members.csv").root.to_numpy()
        assert len(np.unique(ids))==1624
        return ids
    d = pd.read_csv("docs/49zzdu-members.csv")
    ids = d.loc[d.cutoff==.5,"root"].to_numpy()
    assert len(np.unique(ids))==1620
    return ids


def interrupt(brain,tag,h,times,cells,corrected=False):
    from brian2 import ms
    with np.load(f"results/exp49zzdt_cold_{tag}_{h}.npz") as r:
        m = r["times"]<10000
        np.testing.assert_array_equal(times,r["times"][m])
        np.testing.assert_array_equal(cells,r["cells"][m])
    roots = np.array(sorted(brain.index))
    leaders = dr.dq.dn.targets()[:4]
    syn = brain.synapses
    edges = np.flatnonzero(np.isin(syn.j[:],np.searchsorted(roots,leaders)))
    pre,post = np.asarray(syn.i[:])[edges],np.asarray(syn.j[:])[edges]
    with np.load("results/exp49j.npz") as f:
        np.testing.assert_array_equal(roots,f["roots"])
        frozen = f["sources"]
        keep = np.isin(roots[pre],component(corrected))&(pre!=post)&(corrected|~np.isin(pre,f["sources"]))&(np.asarray(syn.w_[:])[edges]>0)
        ref = (np.isin(roots[f["pre"]],component(corrected))&np.isin(roots[f["post"]],leaders)&
               (f["pre"]!=f["post"])&(corrected|~np.isin(f["pre"],f["sources"]))&(f["signed"]>0))
        expected = np.stack([roots[f["pre"][ref]],roots[f["post"][ref]],f["signed"][ref].astype(np.int64)],axis=1)
    if corrected:
        assert not np.isin(leaders,roots[frozen]).any()
        assert sorted(map(tuple,expected))==list(map(tuple,pd.read_csv("docs/49zzec-edges.csv").to_numpy()))
    keys = edges[keep]
    old = np.asarray(syn.w_[:])[keys].copy()
    links = np.stack([roots[pre[keep]],roots[post[keep]],np.rint(old*1000/.275).astype(np.int64)],axis=1)
    assert set(links[:,1])==set(leaders)
    assert not np.isin(links[:,1],pd.read_csv("docs/49zzbp-pam.csv").root).any()
    assert sorted(map(tuple,links))==sorted(map(tuple,expected))
    np.testing.assert_allclose(old*1000,links[:,2]*.275)
    try:
        syn.w_[keys] = 0
        assert not np.asarray(syn.w_[:])[keys].any()
        brain.net.run(1000*ms)
    finally:
        syn.w_[keys] = old
    np.testing.assert_array_equal(np.asarray(syn.w_[:])[keys],old)
    brain.net.run(1000*ms)
    return links


def collect(corrected=False):
    series = "ed_corrected" if corrected else "dv_interrupt"
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    ids = dr.dq.dn.targets()
    groups = {str(r):np.searchsorted(roots,[r]) for r in ids}
    groups.update(leaders=np.searchsorted(roots,ids[:4]),pam=np.searchsorted(roots,ids[4:12]),
                  cb=np.searchsorted(roots,ids[12:]),rest=np.searchsorted(roots,np.setdiff1d(component(corrected),ids[:12])),
                  all_pam=np.searchsorted(roots,pd.read_csv("docs/49zzbp-pam.csv").root.unique()),
                  brain=np.arange(len(roots)))
    rows = []
    links = None
    for tag in ["bp","bs"]:
        for h in range(8):
            name = f"49zz{tag}_LB3c_{h}.npz"
            with np.load(f"results/exp49zz{series}_{name}") as r,np.load(f"results/exp49zzdt_cold_{name}") as q:
                for key in ["pose","contact","rates","settings","cold_count"]:
                    np.testing.assert_array_equal(r[key],q[key])
                if links is None:
                    links = r["links"]
                np.testing.assert_array_equal(r["links"],links)
                for key in ["times","cells"]:
                    np.testing.assert_array_equal(r[key][r["times"]<10000],q[key][q["times"]<10000])
                for arm,f in [("control",q),("cut",r)]:
                    t = f["times"]
                    y = np.bincount(f["cells"].astype(int)*6+t//5000,minlength=6*len(roots)).reshape(-1,6)
                    for key,m in groups.items():
                        rows.append([tag,h,arm,key,*y[m].sum(0)])
    return pd.DataFrame(rows,columns="tag history arm group start before onset during release after".split()),pd.DataFrame(
        links,columns=["source","target","weight"])


def audit(d,edges,corrected=False):
    if corrected:
        live = set(map(tuple,edges.to_numpy()))
        assert live==set(map(tuple,pd.read_csv("docs/49zzec-edges.csv").to_numpy()))
        assert len(live)==220 and set(map(tuple,pd.read_csv("docs/49zzdv-edges.csv").to_numpy()))<live
    ids = dr.dq.dn.targets()
    assert set(edges.target)==set(ids[:4]) and set(edges.source)<=set(component(corrected))
    assert (edges.weight>0).all() and (edges.source!=edges.target).all()
    assert not edges.duplicated(["source","target"]).any()
    keys = ["tag","history","group"]
    a,b = [d[d.arm==arm].drop(columns="arm").set_index(keys).sort_index() for arm in ["control","cut"]]
    pd.testing.assert_frame_equal(a[["start","before"]],b[["start","before"]])
    ref = pd.read_csv("docs/49zzdt-bins.csv").set_index(keys)
    for j,key in enumerate(["start","before","onset","during","release","after"]):
        common = a.index.intersection(ref.index)
        np.testing.assert_array_equal(a.loc[common,key],ref.loc[common,[f"bin{k}" for k in range(5*j,5*j+5)]].sum(1))
    for label,m in [("leaders",ids[:4]),("pam",ids[4:12]),("cb",ids[12:])]:
        z = d[d.group.isin(map(str,m))].groupby(["tag","history","arm"])[list(a.columns)].sum()
        pd.testing.assert_frame_equal(z,d[d.group==label].set_index(["tag","history","arm"])[list(a.columns)].sort_index())
    rows = []
    def reliable(q):
        return q.sum()>=7 and min(q[::2].sum(),q[1::2].sum())>=3
    for (tag,key),g in a.groupby(level=["tag","group"]):
        ctrl,cut = g.during.to_numpy(),b.loc[g.index,"during"].to_numpy()
        end,restore = g.after.to_numpy(),b.loc[g.index,"after"].to_numpy()
        assert len(ctrl)==8
        if key=="rest":
            hit = 4*cut>=3*ctrl
        else:
            hit = (4 if key in set(map(str,ids[:4])) or key=="leaders" else 2)*cut<=ctrl
        hit &= ctrl>0
        recovery = (end>0)&(2*restore>=end)
        rows.append([tag,key,ctrl.sum(),cut.sum(),hit.sum(),reliable(hit),end.sum(),restore.sum(),
                     recovery.sum(),reliable(recovery)])
    return pd.DataFrame(rows,columns="tag group control cut n passed end restored recoveries recovered".split())


if __name__=="__main__":
    import sys
    corrected = sys.argv[1:]==["--corrected"]
    series = "ed" if corrected else "dv"
    d,e = collect(corrected)
    s = audit(d,e,corrected)
    print(e.groupby("target").size())
    print(s.to_string(index=False))
    for name,g in [("bins",d),("edges",e),("summary",s)]:
        g.to_csv(f"docs/49zz{series}-{name}.csv",index=False)
