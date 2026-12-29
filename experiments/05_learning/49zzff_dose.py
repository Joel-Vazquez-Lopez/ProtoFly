"""Fixed gain and duration tests under matched rate and subset perturbations."""
from importlib import import_module
from pathlib import Path

import numpy as np
import pandas as pd

fd = import_module("49zzfd_sources")
CB = import_module("49zzdi_onset").CB
bn = import_module("49zzbn_balanced")
ARMS = ["full","half","A","B"]


def seeds():
    return pd.DataFrame([[tag,h,start+h] for tag,start in [("co",509101),("cs",509201)] for h in range(8)],
                        columns=["tag","history","seed"])


def freeze():
    d = seeds()
    for path in Path("docs").glob("49*-*.csv"):
        if path.name=="49zzff-seeds.csv":
            continue
        fields = [k for k in pd.read_csv(path,nrows=0).columns if "seed" in k.lower()]
        if fields:
            old = pd.read_csv(path,usecols=fields)
            for k in fields:
                assert not pd.to_numeric(old[k],errors="coerce").isin(d.seed).any(),(path,k)
    d.to_csv("docs/49zzff-seeds.csv",index=False)


def rates(arm):
    if arm=="omit":
        return np.zeros(20)
    assert arm in ARMS
    r = np.full(20,50 if arm=="half" else 100)
    if arm in ["A","B"]:
        r[int(arm=="A")::2] = 0
    return r


def simulate(brain,roots,edges,trial,outcome,two,matched=False,trio=False):
    from brian2 import ms,seed
    pd.testing.assert_frame_equal(seeds(),pd.read_csv("docs/49zzff-seeds.csv"))
    tag = "cs" if two else "co"
    rows = pd.read_csv(f"docs/49zz{tag}-results.csv",float_precision="round_trip")
    edges.use_reference = True
    targets = np.r_[fd.leaders().source,CB,bn.subtype_roots("LB3c"),bn.subtype_roots("LB3d")].astype(np.int64)
    ids = np.searchsorted(roots,targets)
    np.testing.assert_array_equal(roots[ids],targets)
    schedule = seeds()
    if trio:
        assert not matched
        ho = import_module("49zzho_fresh")
        schedule = ho.seeds()
        pd.testing.assert_frame_equal(schedule,pd.read_csv("docs/49zzho-seeds.csv"))
        trio_ids = np.searchsorted(roots,ho.sources())
        np.testing.assert_array_equal(roots[trio_ids],ho.sources())
    series = "ho" if trio else "fj" if matched else "ff"
    arms = [(a,i) for a in ARMS for i in [0,1]]+[("omit",2)]
    if matched:
        arms = arms[4:8]
    for h in range(8):
        dest = Path(f"results/exp49zz{series}_{tag}_{h}.npz")
        if dest.exists():
            continue
        group = rows[rows.history==h]
        fork = group[group.offset==0]
        row, = fork[fork.stimulus==1].itertuples()
        with np.load(f"results/exp49zz{tag}_{h}.npz") as r:
            edges.trace = r["traces"][group.index.get_loc(row.Index)].copy()
            edges.log.clear()
            edges.whole.clear()
            chosen,vector,scores,obs,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            p = r["paths"]
            for other in fork.itertuples():
                j = group.index.get_loc(other.Index)
                np.testing.assert_array_equal(edges.trace,r["traces"][j])
                np.testing.assert_array_equal(obs,r["obs"][j])
                np.testing.assert_allclose(scores,[other.first_score,other.second_score],rtol=0,atol=1e-7)
                np.testing.assert_allclose(path,p[p[:,0]==other.Index,2:],rtol=0,atol=1e-7)
                assert chosen==other.chosen
        start = len(brain.mon.i)
        end = float(brain.net.t/ms)
        brain.net.store("fork")
        sd = int(schedule.query("tag==@tag and history==@h").seed.iloc[0])
        counts,readouts = [],[]
        events = {}
        for arm,panel in [("verify",0)]+arms:
            print(tag,h,arm,panel,"restoring",flush=True)
            brain.net.restore("fork",restore_random_state=arm=="verify")
            assert len(brain.mon.i)==start and float(brain.net.t/ms)==end
            if arm!="verify":
                seed(sd)
            result = outcome(pose,goals,vector,row.sugar^(panel==1),panel==2,
                             part="full" if arm=="verify" else arm)
            assert result[0]==row.contact and result[4]==(panel+1)%3
            assert result[5]==rates("full" if arm=="verify" else arm)[:12].sum() and result[6]==0
            c = np.asarray(brain.mon.i[start:]).copy()
            t = np.rint((np.asarray(brain.mon.t[start:]/ms)-end)*10).astype(int)
            assert t.min()>=0 and t.max()<10000
            if arm=="verify":
                with np.load(f"results/exp49zzfa_{tag}_{h}.npz") as prior:
                    np.testing.assert_array_equal(c,prior["LB3c_cells"])
                    np.testing.assert_array_equal(t,prior["LB3c_ticks"])
                continue
            x = np.stack([np.bincount(c[t<ms_ * 10],minlength=len(roots))[ids] for ms_ in fd.DURATIONS])
            np.testing.assert_array_equal(x[-1,3:5]-x[0,3:5],result[2:4])
            if matched:
                with np.load(f"results/exp49zzff_{tag}_{h}.npz") as prior:
                    j = 2*ARMS.index(arm)+panel
                    assert sd==prior["seed"]
                    np.testing.assert_array_equal(targets,prior["roots"])
                    np.testing.assert_array_equal(x,prior["counts"][j])
                    np.testing.assert_array_equal(result,prior["readouts"][j])
                events[f"t{len(counts)}"] = t.astype(np.int16)
                events[f"c{len(counts)}"] = c
            if trio:
                select = np.isin(c,trio_ids)
                events[f"t{len(counts)}"] = t[select].astype(np.int16)
                events[f"c{len(counts)}"] = np.searchsorted(trio_ids,c[select]).astype(np.int8)
                events["trio"] = roots[trio_ids]
            counts.append(x)
            readouts.append(result)
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,roots=targets,counts=counts,readouts=readouts,seed=sd,**events)
        tmp.replace(dest)
        print(tag,h,"verified",flush=True)


def collect():
    samples,observed = [],[]
    for q in seeds().itertuples():
        with np.load(f"results/exp49zzff_{q.tag}_{q.history}.npz") as r:
            assert r["seed"]==q.seed
            np.testing.assert_array_equal(r["roots"],[*fd.leaders().source,*CB,*bn.subtype_roots("LB3c"),*bn.subtype_roots("LB3d")])
            samples.append(r["counts"])
            observed.append(r["readouts"])
    return dict(counts=np.stack(samples),readouts=np.stack(observed))


def audit(counts,readouts):
    assert counts.shape==(16,9,4,29) and readouts.shape==(16,9,7)
    assert (counts>=0).all() and (np.diff(counts,axis=2)>=0).all()
    np.testing.assert_array_equal(counts[:,:,-1,3:5]-counts[:,:,0,3:5],readouts[:,:,2:4])
    thresholds = pd.read_csv("docs/49zzfd-summary.csv").query("group=='left_CB0480'").sort_values("ms")
    limits = np.ceil(thresholds.threshold).astype(int).to_numpy()
    np.testing.assert_array_equal(limits,[5,13,26,51])
    details,rows = [],[]
    for j in range(9):
        arm,panel = (ARMS[j//2],fd.PANELS[j%2]) if j<8 else ("omit","omit")
        sel = rates(arm)[:12]>0
        assert (readouts[:,j,4]==(j%2+1 if j<8 else 0)).all()
        assert (readouts[:,j,5]==rates(arm)[:12].sum()).all() and not readouts[:,j,6].any()
        x = counts[:,j]
        active = x[:,:,5+12*(j%2):17+12*(j%2)] if j<8 else x[:,:,5:]
        if j==8:
            sel = np.zeros(24,bool)
        early = active[:,0,sel].sum(1)
        late = (active[:,-1,sel]-active[:,0,sel]).sum(1)
        off = active[:,-1,~sel].sum(1)
        if j<8:
            assert (active[:,-1,sel]>0).all()
        for i,q in enumerate(seeds().itertuples()):
            details.append([q.tag,q.history,q.seed,arm,panel,early[i],late[i],off[i],*x[i,:,2],*readouts[i,j,1:4]])
        predictions = np.column_stack([x[:,:,2]>=limits,readouts[:,j,2:4].min(1)>=2])
        for k,tag in enumerate(["co","cs"]):
            for r,rule in enumerate([*map(str,fd.DURATIONS),"CB0573"]):
                pred = predictions[k*8:k*8+8,r]
                ok = pred==(panel=="LB3c")
                rows.append([tag,arm,panel,rule,pred.sum(),ok.sum(),ok[::2].sum(),ok[1::2].sum(),
                             ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3])
    d = pd.DataFrame(details,columns="tag history seed arm panel early late inactive n100 n250 n500 n1000 mn9 left right".split())
    d["total"] = d.early+d.late
    q = d[d.arm!="omit"]
    assert (q.groupby(["tag","history","arm"]).total.nunique()==1).all()
    means = q.groupby(["tag","arm"]).total.mean().unstack()
    ratios = means[["half","A","B"]].div(means.full,axis=0)
    assert ((ratios>=.45)&(ratios<=.55)).all().all(),ratios
    s = pd.DataFrame(rows,columns="tag arm panel rule detected correct even odd passed".split())
    return d,s


if __name__=="__main__":
    data = collect()
    d,s = audit(**data)
    print(d.groupby(["tag","arm"])[["early","late","total","inactive"]].mean())
    print(s.pivot_table(index=["rule","panel"],columns=["tag","arm"],values="detected",aggfunc="sum"))
    print(s.groupby("rule").passed.all())
    for k,q in [("trials",d),("summary",s)]:
        q.to_csv("docs/49zzff-"+k+".csv",index=False)
    np.savez_compressed("docs/49zzff-replay.npz",**data)
