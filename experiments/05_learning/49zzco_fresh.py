"""Fresh three-arm validation with an empty trace per history."""
from importlib import import_module
from pathlib import Path
import sys
import numpy as np
import pandas as pd

cj = import_module("49zzcj_second")
base = cj.base



def load(freeze=False, two=False, independent=False):
    tag = "49zzcs" if two else "49zzco"
    if independent:
        assert two
        tag = "49zzgj"
    path = Path(f"docs/{tag}-schedule.csv")
    start = 516000 if independent else 507000 if two else 506000
    timing = np.random.default_rng(start)
    sensory = np.random.default_rng(start+1)
    rows = []
    for initial in [0,1]:
        k = timing.permutation([6,7,8,9])
        layout = np.stack([sensory.permutation(4) for _ in range(13)])
        for j,n in enumerate(k):
            h = initial+2*j
            for t,combo in enumerate(np.r_[layout[:n,j],layout[9:,j]]):
                rows.append([h,initial,n+1,t+1,start+101+100*h+t,combo//2,combo%2])
    d = pd.DataFrame(rows,columns="history initial switch episode seed layout first".split())
    d = d.sort_values(["history","episode"],ignore_index=True)
    assert len(d)==d.seed.nunique()==92
    if freeze:
        for p in Path("docs").glob("49*-*.csv"):
            if "seed" in pd.read_csv(p,nrows=0).columns:
                assert not d.seed.isin(pd.read_csv(p,usecols=["seed"]).seed).any(),p
        d.to_csv(path,index=False,mode="x")
    else:
        pd.testing.assert_frame_equal(pd.read_csv(path),d)
    return d


def expanded(two=False,independent=False):
    parts = []
    for h,g in load(two=two,independent=independent).groupby("history"):
        parts.append(g.iloc[:-4].assign(arm="prefix"))
        for arm in ["move","omit","stay"]:
            parts.append(g.tail(4).assign(arm=arm))
    d = pd.concat(parts,ignore_index=True)
    d["offset"] = d.episode-d.switch
    d["sugar"] = d.initial^(d.arm=="move").astype(int)
    return d


def restriction_tag(independent,complement,freeze_leader,freeze_peer,pair_live=False):
    if pair_live:
        assert independent and not (complement or freeze_leader or freeze_peer)
        return "49zzgt"
    if independent:
        return {(False,False):"49zzgj",(True,False):"49zzgk",
                (False,True):"49zzgm",(True,True):"49zzgo"}[freeze_leader,freeze_peer]
    return "49zzgh" if complement else "49zzgg"


def simulate(block,edges,trial,outcome,two=False,restricted=False,complement=False,independent=False,freeze_leader=False,freeze_peer=False,pair_live=False):
    assert not pair_live or (independent and restricted)
    assert not freeze_peer or independent
    assert not freeze_leader or independent
    assert not independent or (restricted and not complement)
    assert not complement or restricted
    tag = "49zzcs" if two else "49zzco"
    if restricted:
        assert two
        tag = restriction_tag(independent,complement,freeze_leader,freeze_peer,pair_live)
        gg = import_module("49zzgg_live")
    d = expanded(two,independent)
    rules = import_module("49zw_omissions")
    edges.use_reference = True
    for h in range(block,8,2):
        dest = Path(f"results/exp{tag}_{h}.npz")
        if dest.exists():
            if restricted:
                with np.load(dest) as prior_data:
                    gg.verify(h,prior_data,complement,independent,freeze_leader,freeze_peer,pair_live)
            continue
        w = np.zeros(5068)
        records,paths,obs,diag,traces,final = [],[],[],[],[],[]
        for row in d[d.history==h].itertuples():
            if row.offset==0:
                if row.arm=="move":
                    fork = w.copy()
                w = fork.copy()
            edges.trace = w.copy()
            edges.log.clear()
            edges.whole.clear()
            chosen,vector,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            if row.offset==0:
                if row.arm=="move":
                    prior = np.stack(edges.whole)
                else:
                    np.testing.assert_array_equal(edges.whole,prior)
            omit = row.arm=="omit" and row.offset==0
            contact,mn9,left,right,*stim = outcome(pose,goals,vector,row.sugar,omit)
            traces.append(w.copy())
            w = rules.update(w,vector,-1 if contact<0 else 30*int(min(left,right)>=1+int(two)))
            final.append(w.copy())
            paths.extend([[row.Index,row.episode,*step] for step in path])
            obs.append(x)
            diag.append(np.array(edges.log))
            records.append([row.episode,row.seed,row.layout,row.first,row.sugar,chosen,contact,mn9,
                            50*len(path),min(z[13] for z in path),*scores,left,right,*stim])
            print(h,row.Index,flush=True)
        tmp = dest.with_suffix(".partial.npz")
        data = dict(records=records,paths=paths,obs=obs,diag=diag,traces=traces,final=final)
        if restricted:
            data["mask"] = gg.selected(complement,freeze_leader,freeze_peer,pair_live)
            gg.verify(h,{key:np.asarray(value) for key,value in data.items()},complement,independent,freeze_leader,freeze_peer,pair_live)
        np.savez_compressed(tmp,**data)
        tmp.replace(dest)


if __name__=="__main__" and sys.argv[1:]==["--freeze"]:
    print(load(True).groupby("history").head(1))


def audit(d,p,a,two=False,independent=False):
    manifest = expanded(two,independent)
    assert len(d)==156 and set(p.trial)==set(range(156))
    pd.testing.assert_frame_equal(d[manifest.columns],manifest)
    with np.load("docs/49zzw-replay.npz") as f:
        center = f["center"]
    scores = cj.ci.ch.reconstruct(d.assign(policy=1),a,np.zeros((156,2)))
    np.testing.assert_allclose(scores,d[["first_score","second_score"]],atol=1e-7,rtol=0)
    np.testing.assert_array_equal(d.chosen,d["first"]^scores.argmax(1))
    np.testing.assert_array_equal(d.correct,d.contact==d.sugar)
    omitted = (d.arm=="omit")&(d.offset==0)
    stim = np.where(d.contact<0,-1,np.where(omitted,0,np.where(d.correct,1,2)))
    np.testing.assert_array_equal(d.stimulus,stim)
    np.testing.assert_array_equal(d.drive,1200*(stim>0))
    assert (d.off_drive==0).all()
    detected = (d.left>int(two))&(d.right>int(two))
    np.testing.assert_array_equal(d.taste_ok,(d.contact>=0)&(detected==(stim==1)))

    def identical(i,j):
        for key in ["traces","obs","diag"]:
            np.testing.assert_array_equal(a[key][i],a[key][j])
        np.testing.assert_array_equal(p.loc[p.trial==i,base.PATH[1:]],p.loc[p.trial==j,base.PATH[1:]])
        assert d.chosen[i]==d.chosen[j]

    matched = 0
    for h,g in d.groupby("history"):
        w = np.zeros(5068)
        for row in g.itertuples():
            i = row.Index
            path = p[p.trial==i]
            assert len(path)*50==row.ms and (path.episode==row.episode).all() and path.up.min()==row.up
            base.audit_path(path,row)
            if row.offset==0:
                if row.arm=="move":
                    start,fork = i,w.copy()
                else:
                    w = fork.copy()
                    identical(start,i)
                    if row.arm=="omit" and row.contact>=0 and not detected[start] and not detected[i]:
                        matched += 1
                        identical(start+1,i+1)
            np.testing.assert_array_equal(w,a["traces"][i])
            if row.contact>=0:
                x = a["obs"][i]-center[a["diag"][i,:,0].astype(int)]
                idx = row.first^row.chosen
                v = x[idx]-x[1-idx]
                w = .6*w+(1 if detected[i] else -1)*(v/max(1.,np.linalg.norm(v)))
            np.testing.assert_array_equal(w,a["final"][i])
    triples = d[d.offset>=0].pivot(index=["initial","history","offset"],columns="arm",values="correct")
    triples["joint"] = triples.all(axis=1)
    triples = triples.reset_index().rename_axis(columns=None)
    late = triples[triples.offset>=2]
    acq = d[(d.arm=="prefix")&d.episode.between(2,4)]
    gates = dict(upright=d.up.min()>=.8,taste=d.taste_ok.mean()>=.95,
                 forks=d[d.offset==0].taste_ok.sum()==24,acq=acq.correct.sum()>=20,
                 stable=d[d.offset==-1].correct.sum()>=7,returns=triples[triples.offset==1].omit.sum()>=7,
                 arms=late[["move","omit","stay"]].sum().min()>=14,joint=late.joint.sum()>=12,
                 odor=late.groupby("initial").joint.sum().min()>=6,
                 history=late.groupby("history").joint.sum().min()>=1)
    if two:
        gates["perfect_taste"] = d.taste_ok.all()
    return triples,gates,matched


def report(two=False,restricted=False,complement=False,independent=False,freeze_leader=False,freeze_peer=False,pair_live=False):
    assert not pair_live or (independent and restricted)
    assert not freeze_peer or independent
    assert not freeze_leader or independent
    assert not independent or (restricted and not complement)
    assert not complement or restricted
    tag = "49zzcs" if two else "49zzco"
    if restricted:
        assert two
        tag = restriction_tag(independent,complement,freeze_leader,freeze_peer,pair_live)
    data = {k:[] for k in ["obs","diag","traces","final","records","paths"]}
    for h in range(8):
        with np.load(f"results/exp{tag}_{h}.npz") as r:
            if restricted:
                import_module("49zzgg_live").verify(h,r,complement,independent,freeze_leader,freeze_peer,pair_live)
            for k in data:
                data[k].append(r[k])
    a = {k:np.concatenate(v) for k,v in data.items()}
    d = pd.DataFrame(a.pop("records"),columns=base.RECORD+["left","right","stimulus","drive","off_drive"])
    for c in base.RECORD[:9]+["left","right"]:
        d[c] = d[c].astype(int)
    p = pd.DataFrame(a.pop("paths"),columns=base.PATH)
    for c in ["history","initial","switch","arm","offset"]:
        d[c] = expanded(two,independent)[c]
    d["correct"] = d.contact==d.sugar
    d["taste_ok"] = (d.contact>=0)&(((d.left>int(two))&(d.right>int(two)))==(d.stimulus==1))
    triples,gates,matched = audit(d,p,a,two,independent)
    print(gates,matched)
    if two:
        print("one-spike errors",(((d.left>0)&(d.right>0))!=(d.stimulus==1)).sum())
    print(triples.groupby(["initial","offset"])[["move","omit","stay","joint"]].sum())
    print("taste",d.taste_ok.sum(),"up",d.up.min(),"acq",d[d.episode.between(2,4)].correct.sum(),
          "last",d[d.offset==-1].correct.sum(),"reached",(d.contact==d.chosen).sum())
    for name,frame in [("results",d),("paths",p),("triples",triples)]:
        frame.to_csv(f"docs/{tag}-{name}.csv",index=False)
    np.savez_compressed(f"docs/{tag}-replay.npz",**a)


if __name__=="__main__" and len(sys.argv)==1:
    report()
