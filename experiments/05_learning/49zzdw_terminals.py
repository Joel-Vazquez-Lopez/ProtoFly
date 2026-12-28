"""Diagnostic contact-only interruption of direct tonic inputs to active PAM."""
from contextlib import contextmanager
from importlib import import_module

import numpy as np
import pandas as pd

dn = import_module("49zzdn_before")
TAGS = ["bp","bs"]
PANELS = ["LB3c","LB3d"]


def expected():
    ids = dn.targets()
    e = pd.read_csv("docs/49zzdl-edges.csv")
    assert set(e.root)==set(ids[4:12]) and len(set(ids[:4]))==4
    q = e[e.source.isin(ids[:4])&(e.weight>0)]
    assert set(q.source)==set(ids[:4]) and set(q.root)==set(ids[4:12])
    return q[["source","root","weight"]].sort_values(["source","root"],ignore_index=True)


@contextmanager
def disconnect(brain,tag,h):
    from brian2 import ms
    ticks = np.rint((np.asarray(brain.mon.t/ms)-float(brain.net.t/ms))*10).astype(int)
    keep = ticks>=-5000
    with np.load(f"results/exp49zzdn_{tag}_{h}.npz") as r:
        np.testing.assert_array_equal(ticks[keep],r["times"])
        np.testing.assert_array_equal(np.asarray(brain.mon.i)[keep],r["cells"])
    roots = np.array(sorted(brain.index))
    syn = brain.synapses
    ref = expected()
    rows = np.flatnonzero(np.isin(syn.j[:],np.searchsorted(roots,ref.root)))
    sources = roots[np.asarray(syn.i[:])[rows]]
    rows = rows[np.isin(sources,ref.source)&(np.asarray(syn.w_[:])[rows]>0)]
    old = np.asarray(syn.w_[:])[rows].copy()
    live = pd.DataFrame(dict(source=roots[np.asarray(syn.i[:])[rows]],
                             root=roots[np.asarray(syn.j[:])[rows]],weight=old*1000/.275))
    pd.testing.assert_frame_equal(live.sort_values(["source","root"],ignore_index=True),ref,
                                  check_dtype=False,rtol=0,atol=1e-8)
    try:
        syn.w_[rows] = 0
        assert not np.asarray(syn.w_[:])[rows].any()
        yield
    finally:
        syn.w_[rows] = old
        np.testing.assert_array_equal(np.asarray(syn.w_[:])[rows],old)


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    bn = import_module("49zzbn_balanced")
    events,counts = [],[]
    for tag in TAGS:
        for panel in PANELS:
            ids = np.array(bn.subtype_roots(panel))
            for h in range(8):
                with np.load(f"results/exp49zzdw_49zz{tag}_{panel}_{h}.npz") as r:
                    np.testing.assert_array_equal(roots[r["indices"]],r["roots"])
                    t,c = r["times"],r["cells"]
                    m = np.isin(c,r["indices"])
                    events.append(pd.DataFrame(dict(tag=tag,panel=panel,history=h,root=roots[c[m]],tick=t[m])))
                    selected = np.r_[r["roots"],ids,dn.di.CB]
                    x = [np.bincount(c[mask],minlength=len(roots))[np.searchsorted(roots,selected)]
                         for mask in [t<1000,t>=1000]]
                    counts.append(pd.DataFrame(dict(tag=tag,panel=panel,history=h,root=selected,
                                                    early=x[0],late=x[1])))
    return pd.concat(events,ignore_index=True),pd.concat(counts,ignore_index=True)


def reliable(x):
    return x.sum()>=7 and min(x[::2].sum(),x[1::2].sum())>=3


def audit(events,counts):
    cells = pd.read_csv("docs/49zzbp-pam.csv").drop_duplicates("root")
    ref = pd.read_csv("docs/49zzdh-counts.csv")
    active = dn.targets()[4:12]
    assert len(cells)==307 and len(counts)==32*321
    keys = ["tag","panel","history","root"]
    assert not counts.duplicated(keys).any() and not events.duplicated().any()
    assert events.tick.between(0,9999).all() and events.root.isin(cells.root).all()
    g = counts[counts.root.isin(cells.root)].set_index(keys)
    assert len(g)==len(ref)
    for name,q in [("early",events[events.tick<1000]),("late",events[events.tick>=1000])]:
        z = q.groupby(keys).size()
        np.testing.assert_array_equal(g[name],z.reindex(g.index,fill_value=0))
        assert g[name].sum()==len(q)
    meta = pd.read_csv("docs/49zzdi-events.csv")
    groups = {"all":cells.root,"eight":active,"left":cells[cells.side=="left"].root,
              "right":cells[cells.side=="right"].root}
    groups.update({str(root):[root] for root in cells.root})
    rows,contacts,losses = [],[],[]
    for tag in TAGS:
        late,early = [],[]
        for panel in PANELS:
            q = counts[(counts.tag==tag)&(counts.panel==panel)].pivot(index="history",columns="root",values="late")
            sensor = meta[(meta.panel==panel)&meta.sensor].root.unique()
            assert len(sensor)==12 and q.shape==(8,321) and (q[sensor]>0).all().all()
            cb = q[dn.di.CB].to_numpy()
            np.testing.assert_array_equal(cb.min(1)>=2,np.full(8,panel=="LB3c"))
            total = q[sensor].sum(1).to_numpy()
            if panel=="LB3c":
                prior = total
            else:
                np.testing.assert_array_equal(total,prior)
            baseline = ref[(ref.tag==tag)&(ref.panel==panel)&ref.root.isin(active)].groupby("history").late.sum().to_numpy()
            cut = q[active].sum(1).to_numpy()
            ok = (baseline>0)&(4*cut<=baseline)
            losses.append([tag,panel,baseline.sum(),cut.sum(),ok.sum(),ok[::2].sum(),ok[1::2].sum(),reliable(ok)])
            for h in range(8):
                contacts.append([tag,panel,h,total[h],*cb[h],baseline[h],cut[h]])
            part = g.loc[(tag,panel)]
            late.append(part.late.unstack().reindex(columns=cells.root))
            early.append(part.early.unstack().reindex(columns=cells.root))
        for label,ids in groups.items():
            a,b = [z[ids].sum(1).to_numpy() for z in late]
            delta = a-b
            win = delta>0
            rows.append([tag,label,*[z[ids].sum().sum() for z in early],a.sum(),b.sum(),delta.mean(),
                         win.sum(),win[::2].sum(),win[1::2].sum(),delta.mean()>=1 and reliable(win)])
    return (pd.DataFrame(rows,columns="tag group early_c early_d late_c late_d gain n even odd passed".split()),
            pd.DataFrame(contacts,columns="tag panel history sensory left right baseline cut".split()),
            pd.DataFrame(losses,columns="tag panel baseline cut n even odd passed".split()))


if __name__=="__main__":
    events,counts = collect()
    s,c,l = audit(events,counts)
    print(l.to_string(index=False))
    print(s[(s.late_c+s.late_d+s.early_c+s.early_d)>0].to_string(index=False))
    print("replicated",s.groupby("group").passed.all().sum())
    for k,g in [("events",events),("counts",counts),("summary",s),("contacts",c),("reduction",l),("edges",expected())]:
        g.to_csv(f"docs/49zzdw-{k}.csv",index=False)
