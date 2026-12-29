"""Fresh first learning events and four matched second-sniff choices."""
from importlib import import_module
from pathlib import Path
import sys

import numpy as np
import pandas as pd

live = import_module("49zzgg_live")
co = live.co
TAGS = ["gj","gk","gm","go"]


def schedule(freeze=False,pair_only=False):
    start = 518000 if pair_only else 517000
    rng = np.random.default_rng(start)
    rows = []
    for initial in range(2):
        for ep in range(2):
            for j,c in enumerate(rng.permutation(np.tile(np.arange(4),2))):
                h = 2*j+initial
                rows.append([h,initial,ep+1,start+101+2*h+ep,c//2,c%2])
    d = pd.DataFrame(rows,columns="history initial episode seed layout first".split()).sort_values(
        ["history","episode"],ignore_index=True)
    assert d.seed.nunique()==32 and d.groupby(["initial","episode","layout","first"]).size().eq(2).all()
    path = Path("docs/49zzgs-schedule.csv" if pair_only else "docs/49zzgq-schedule.csv")
    if freeze:
        for p in Path("docs").glob("49*-*.csv"):
            if "seed" in pd.read_csv(p,nrows=0).columns:
                assert not d.seed.isin(pd.read_csv(p,usecols=["seed"]).seed).any(),p
        d.to_csv(path,index=False,mode="x")
    else:
        pd.testing.assert_frame_equal(pd.read_csv(path),d)
    return d


def simulate(block,edges,roots,restriction,trial,outcome,pair_only=False):
    d = schedule(pair_only=pair_only)
    rules = import_module("49zw_omissions")
    edges.use_reference = True
    masks = [live.Restriction(edges,roots,False,j in [1,3],j in [2,3]).keep for j in range(4)]
    np.testing.assert_array_equal(masks[3],masks[1]&masks[2])

    def prepare(index,w):
        restriction.keep = masks[index]
        edges.trace = w.copy()
        edges.log.clear()
        edges.whole.clear()

    def sniff(r,index,w):
        prepare(index,w)
        return trial(r.seed,r.layout,r.first,observe_only=True)

    if block==0:
        ref = co.expanded(True,True).iloc[1]
        for j,tag in enumerate(TAGS):
            with np.load(f"docs/49zz{tag}-replay.npz") as f:
                obs,diag,_ = sniff(next(pd.DataFrame([ref]).itertuples()),j,f["traces"][1])
                np.testing.assert_array_equal(obs,f["obs"][1])
                np.testing.assert_array_equal(diag,f["diag"][1])
        print("Four matched controls passed",flush=True)
    tag = "gs" if pair_only else "gq"
    if pair_only:
        pair = masks[0]&~masks[3]
        post = roots[np.asarray(edges.syn.j[edges.edges])]
        np.testing.assert_array_equal(pair,np.isin(post,[live.LEADER,live.PEER]))
        masks = [masks[0],pair,masks[3],np.zeros_like(pair)]
        assert [int(m.sum()) for m in masks]==[10788,1355,9433,0]
        print("Pair test masks verified",flush=True)
    for h in range(block,16,2):
        dest = Path(f"results/exp49zz{tag}_{h}.npz")
        r,s = d[d.history==h].itertuples()
        if dest.exists():
            with np.load(dest) as f:
                np.testing.assert_array_equal(f["seeds"],[r.seed,s.seed])
            continue
        prepare(0,np.zeros(5068))
        chosen,v,scores,x,path,pose,goals,_ = trial(r.seed,r.layout,r.first)
        diag = np.asarray(edges.log)
        out = outcome(pose,goals,v,r.initial,False)
        contact,mn9,left,right,*stim = out
        w = rules.update(edges.trace,v,-1 if contact<0 else 30*int(min(left,right)>=2))
        tests = [sniff(s,j,w) for j in range(4)]
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,seeds=[r.seed,s.seed],obs=np.stack([x]+[t[0] for t in tests]),
                            diag=np.stack([diag]+[t[1] for t in tests]),scores=np.stack([scores]+[t[2] for t in tests]),
                            w=w,path=path,feedback=[chosen,*out])
        tmp.replace(dest)
        print("saved",h,flush=True)


if __name__=="__main__" and sys.argv[1:]==["--freeze"]:
    print(schedule(True).shape)


def collect(pair_only=False):
    tag = "gs" if pair_only else "gq"
    data = {}
    paths = []
    for h in range(16):
        with np.load(f"results/exp49zz{tag}_{h}.npz") as f:
            for k in f.files:
                if k!="path":
                    data.setdefault(k,[]).append(f[k])
            paths.append(f["path"])
    return dict(**{k:np.stack(v) for k,v in data.items()},paths=np.concatenate(paths),lengths=np.array(list(map(len,paths))))


def decisions(seeds,obs,diag,scores,w,feedback,paths,lengths,pair_only=False):
    d = schedule(pair_only=pair_only)
    np.testing.assert_array_equal(d.seed.to_numpy().reshape(16,2),seeds)
    assert len(lengths)==16 and sum(lengths)==len(paths)
    z = d[d.episode==1].reset_index(drop=True).copy()
    q = d[d.episode==2].reset_index(drop=True)
    for k,v in zip("chosen contact mn9 left right stimulus drive off".split(),feedback.T,strict=True):
        z[k] = v.astype(int)
    z["ms"] = lengths*50
    z["up"] = [part[:,13].min() for part in np.split(paths,np.cumsum(lengths)[:-1])]
    for row,part in zip(z.itertuples(),np.split(paths,np.cumsum(lengths)[:-1]),strict=True):
        co.base.audit_path(pd.DataFrame(part,columns=co.base.PATH[2:]).assign(episode=1),row)
    assert (z.contact>=0).all() and (z.chosen==z.contact).all()
    z["received"] = z.contact==z.initial
    np.testing.assert_array_equal(z.stimulus,np.where(z.received,1,2))
    assert (z.drive==1200).all() and not z.off.any()
    z["detected"] = (z.left>=2)&(z.right>=2)
    beta = pd.read_csv("docs/49zzcg-model.csv",float_precision="round_trip").beta.to_numpy()
    sides = pd.read_csv("docs/49zzcg-kcs.csv").side
    x = np.concatenate([diag[:,:,:,1:]]+[obs[:,:,:,sides==s].sum(3,keepdims=True) for s in ["left","right"]],axis=3)
    np.testing.assert_allclose(x@beta,scores,atol=1e-7,rtol=0)
    np.testing.assert_array_equal(z.chosen,z["first"]^scores[:,0].argmax(1))
    with np.load("docs/49zzw-replay.npz") as f:
        center = f["center"]
    for h,row in enumerate(z.itertuples()):
        y = obs[h,0]-center[diag[h,0,:,0].astype(int)]
        j = row.chosen^row.first
        v = y[j]-y[1-j]
        np.testing.assert_array_equal(w[h],(1 if row.detected else -1)*(v/max(1.,np.linalg.norm(v))))
    z["next_layout"],z["next_first"] = q.layout,q["first"]
    labels = ["baseline","pair","ten","none"] if pair_only else TAGS
    for j,key in enumerate(labels,1):
        z[key+"_margin"] = (scores[:,j,1]-scores[:,j,0])*np.where(q["first"]==q.initial,-1,1)
        z[key] = (q["first"]^scores[:,j].argmax(1))==q.initial
    return z


def audit(**data):
    from scipy.stats import fisher_exact
    z = decisions(**data)
    z["unique_loss"] = z.gj&z.gk&z.gm&~z.go
    grouped = z.groupby("initial")[TAGS+["unique_loss"]].sum()
    c = grouped.unique_loss.to_numpy()
    p = fisher_exact(np.stack([c,8-c],axis=1),alternative="two-sided").pvalue
    valid = (z.detected==z.received).all() and z.up.min()>=.8 and grouped.gj.min()>=7
    rows = []
    for label in ["gk","gm"]:
        contrast = z[label].astype(int)-z.go.astype(int)
        n = int((contrast!=0).sum())
        null = n-2*np.array([k.bit_count() for k in range(1<<n)])
        rows.append([label,contrast.sum(),(abs(null)>=abs(contrast.sum())).mean()])
    s = pd.DataFrame(rows,columns="single extra_hits paired_p".split())
    s["fisher_p"] = p
    s["intact"] = valid
    s["replicated"] = valid and c.sum()>=3
    s["direction"] = valid and c[0]>=c[1]+2
    s["supported"] = valid and (s.extra_hits>0).all() and (s.paired_p<=.025).all()
    return z,s


if __name__=="__main__" and len(sys.argv)==1:
    data = collect()
    z,s = audit(**data)
    print(z[["history","initial","received","next_layout","next_first",*TAGS,"unique_loss"]].to_string(index=False))
    print(z.groupby("initial")[TAGS+["unique_loss"]].sum())
    print(s.to_string(index=False))
    print("minimum upright",z.up.min())
    z.to_csv("docs/49zzgq-trials.csv",index=False)
    s.to_csv("docs/49zzgq-summary.csv",index=False)
    np.savez_compressed("docs/49zzgq-replay.npz",**data)
