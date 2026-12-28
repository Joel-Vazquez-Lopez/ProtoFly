"""49zzcj. Continue the moved 49zzci histories without clearing learned traces."""
from importlib import import_module
from pathlib import Path
import sys
import numpy as np
import pandas as pd

ci = import_module("49zzci_repeat")
base = import_module("49zzp_report")
PATH = Path("docs/49zzcj-schedule.csv")


def carry():
    d = pd.read_csv("docs/49zzci-results.csv",float_precision="round_trip")
    paths = pd.read_csv("docs/49zzci-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzci-replay.npz") as r:
        a = dict(r)
    ci.ch.bw.audit_contacts(d)
    ci.ch.bw.paired.audit(d,paths,a,ci.load,ci.ch.reconstruct)
    g = d.query("policy==1 and arm=='move' and offset==3").sort_values("history")
    assert g.history.tolist()==list(range(8)) and g.correct.all() and g.detected.all()
    return a["final"][g.index].copy(),a["center"]


def load(freeze=False):
    timing = np.random.default_rng(505000)
    sensory = np.random.default_rng(505001)
    rows = []
    for initial in [0,1]:
        k = timing.permutation([1,1,2,2])
        layout = np.stack([sensory.permutation(4) for _ in range(6)])
        for j,n in enumerate(k):
            h = initial+2*j
            for t,combo in enumerate(np.r_[layout[:n,j],layout[2:,j]]):
                rows.append([h,initial,n+1,t+1,505101+100*h+t,combo//2,combo%2])
    d = pd.DataFrame(rows,columns="history initial switch episode seed layout first".split())
    d = d.sort_values(["history","episode"],ignore_index=True)
    assert len(d)==d.seed.nunique()==44
    for p in Path("docs").glob("49*-*.csv"):
        if (freeze or p.name < "49zzcj-") and not p.name.startswith("49zzcj-") and "seed" in pd.read_csv(p,nrows=0).columns:
            assert not d.seed.isin(pd.read_csv(p,usecols=["seed"]).seed).any(),p
    if freeze:
        carry()
        d.to_csv(PATH,index=False,mode="x")
    else:
        pd.testing.assert_frame_equal(pd.read_csv(PATH),d)
    return d


def simulate(block,edges,trial,outcome):
    manifest = load()
    bank,_ = carry()
    rules = import_module("49zw_omissions")
    edges.use_reference = True
    for h in range(block,8,2):
        dest = Path(f"results/exp49zzcj_{h}.npz")
        if dest.exists():
            continue
        memory = bank[h].copy()
        records,paths,obs,diag,traces,final = [],[],[],[],[],[]
        rows = list(manifest[manifest.history==h].itertuples())
        n = len(rows)-4
        for t,row in enumerate(rows+rows[-4:]):
            if t==n:
                fork = memory.copy()
            if t==n+4:
                memory = fork.copy()
            target = row.initial if n<=t<n+4 else 1-row.initial
            edges.trace = memory.copy()
            edges.log.clear()
            edges.whole.clear()
            chosen,vector,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            if t==n:
                prior = np.stack(edges.whole)
            if t==n+4:
                np.testing.assert_array_equal(edges.whole,prior)
            contact,mn9,left,right,*stim = outcome(pose,goals,vector,target,False)
            traces.append(memory.copy())
            memory = rules.update(memory,vector,-1 if contact<0 else 30*int(min(left,right)>0))
            final.append(memory.copy())
            paths.extend([[t,row.episode,*step] for step in path])
            obs.append(x)
            diag.append(np.array(edges.log))
            records.append([row.episode,row.seed,row.layout,row.first,target,chosen,contact,mn9,
                            50*len(path),min(z[13] for z in path),*scores,left,right,*stim])
            print(h,t,"verified",flush=True)
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,records=records,paths=paths,obs=obs,diag=diag,traces=traces,final=final)
        tmp.replace(dest)


if __name__=="__main__" and sys.argv[1:]==["--freeze"]:
    print(load(True).groupby("history").head(1))



def audit(d, paths, a):
    manifest = load()
    bank, center = carry()
    np.testing.assert_array_equal(a["center"], center)
    assert len(d)==76 and set(paths.trial)==set(d.index)
    assert a["obs"].shape==(76,2,5068) and a["diag"].shape==(76,2,31)
    scores = ci.ch.reconstruct(d.assign(policy=1), a, np.zeros((len(d),2)))
    np.testing.assert_allclose(scores,d[["first_score","second_score"]],atol=1e-7,rtol=0)
    np.testing.assert_array_equal(d.chosen,d["first"]^scores.argmax(1))
    np.testing.assert_array_equal(d.sugar,np.where(d.arm=="move",d.initial,1-d.initial))
    np.testing.assert_array_equal(d.correct,d.contact==d.sugar)
    np.testing.assert_array_equal(d.taste_ok,(d.contact>=0)&(((d.left>0)&(d.right>0))==d.correct))
    np.testing.assert_array_equal(d.stimulus,np.where(d.contact<0,-1,np.where(d.correct,1,2)))
    np.testing.assert_array_equal(d.drive,1200*(d.contact>=0))
    assert (d.off_drive==0).all()
    for h in range(8):
        g = d[d.history==h]
        m = manifest[manifest.history==h]
        expected = pd.concat([m,m.tail(4)],ignore_index=True)
        pd.testing.assert_frame_equal(g[m.columns].reset_index(drop=True),expected)
        assert g.arm.tolist()==["prefix"]*(len(m)-4)+["move"]*4+["stay"]*4
        np.testing.assert_array_equal(g.offset,g.episode-g.switch)
        w = bank[h].copy()
        for row in g.itertuples():
            i = row.Index
            p = paths[paths.trial==i]
            assert len(p)*50==row.ms and (p.episode==row.episode).all() and p.up.min()==row.up
            base.audit_path(p,row)
            if row.offset==0:
                if row.arm=="move":
                    start,fork = i,w.copy()
                else:
                    w = fork.copy()
                    for key in ["obs","diag","traces"]:
                        np.testing.assert_array_equal(a[key][start],a[key][i])
                    cols = [c for c in base.RECORD if c not in ("sugar","mn9")]
                    np.testing.assert_array_equal(d.loc[start,cols],d.loc[i,cols])
                    np.testing.assert_array_equal(paths.loc[paths.trial==start,base.PATH[1:]],p[base.PATH[1:]])
            np.testing.assert_array_equal(w,a["traces"][i])
            if row.contact>=0:
                x = a["obs"][i]-center[a["diag"][i,:,0].astype(int)]
                j = row.chosen^row.first
                v = x[j]-x[1-j]
                sign = 1 if min(row.left,row.right)>0 else -1
                w = .6*w+sign*(v/max(1.,np.linalg.norm(v)))
            np.testing.assert_array_equal(w,a["final"][i])
    pairs = d[d.offset>=0].pivot(index=["initial","history","offset"],columns="arm",values="correct")
    pairs = pairs.reset_index().rename_axis(columns=None)
    pairs["paired"] = pairs.move & pairs.stay
    late = pairs[pairs.offset>=2]
    gates = dict(upright=d.up.min()>=.8,taste=d.taste_ok.mean()>=.9,
                 fork=d[d.offset==0].taste_ok.sum()==16,stable=d[d.offset<0].correct.sum()>=10,
                 last=d[d.offset==-1].correct.sum()>=6,late=late.paired.sum()>=12,
                 odor=late.groupby("initial").paired.sum().min()>=6,
                 history=late.groupby("history").paired.sum().min()>=1)
    return pairs,gates


def report():
    manifest = load()
    frames,paths = [],[]
    bank = {k:[] for k in ("traces","final","obs","diag")}
    offset = 0
    for h in range(8):
        with np.load(f"results/exp49zzcj_{h}.npz") as r:
            g = pd.DataFrame(r["records"],columns=base.RECORD+["left","right","stimulus","drive","off_drive"])
            for c in base.RECORD[:9]+["left","right"]:
                g[c] = g[c].astype(int)
            g["history"],g["initial"] = h,h%2
            g["switch"] = int(manifest[manifest.history==h].switch.iloc[0])
            g["offset"] = g.episode-g.switch
            g["arm"] = ["prefix"]*(len(g)-8)+["move"]*4+["stay"]*4
            p = pd.DataFrame(r["paths"],columns=base.PATH)
            p["trial"] = p.trial.astype(int)+offset
            offset += len(g)
            paths.append(p)
            frames.append(g)
            for k in bank:
                bank[k].append(r[k])
    a = {k:np.concatenate(v) for k,v in bank.items()}
    a["center"] = carry()[1]
    d = pd.concat(frames,ignore_index=True)
    p = pd.concat(paths,ignore_index=True)
    d["correct"] = d.contact==d.sugar
    d["taste_ok"] = (d.contact>=0)&(((d.left>0)&(d.right>0))==d.correct)
    pairs,gates = audit(d,p,a)
    for name,frame in [("results",d),("paths",p),("pairs",pairs)]:
        frame.to_csv(f"docs/49zzcj-{name}.csv",index=False)
    np.savez_compressed("docs/49zzcj-replay.npz",**a)
    print(gates,all(gates.values()))
    print(d.groupby(["arm","offset"]).correct.agg(["sum","size"]))
    print(pairs.groupby("offset").paired.sum())
    print(pairs[pairs.offset>=2].groupby(["initial","history"]).paired.sum())
    print("taste",d.taste_ok.sum(),"up",d.up.min(),"reached",(d.contact==d.chosen).sum(),
          "ties",(d.first_score==d.second_score).sum())


if __name__=="__main__" and len(sys.argv)==1:
    report()
