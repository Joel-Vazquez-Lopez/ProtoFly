"""Verify and score A106 neutral walking and its paired inherited controls."""
import numpy as np
import pandas as pd
from neutral_drift import BASE, SEEDS, path, runs, schedule


def check(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=1e-7,equal_nan=False)


def rotation(p):
    return -np.diff(np.unwrap(p[:,5]))


def bootstrap(post):
    groups = [g.extra.to_numpy() for _,g in post.groupby("seed")]
    assert len(groups)==16
    draws = np.random.default_rng(706000).integers(16,size=(10000,16))
    values = [np.median(np.concatenate([groups[j] for j in sample])) for sample in draws]
    return np.percentile(values,[2.5,97.5])


def analyze(data):
    validation,seconds,controls,turns = [],[],[],[]
    baseline = data[657001,"matched"]
    prior = pd.read_csv("docs/phase2-a105-turns.csv").set_index(["seed","epoch"])
    with np.load("docs/phase2-a81-memory.npz") as a, np.load("docs/phase2-a105-body.npz") as b:
        for (seed,mode),f in sorted(data.items()):
            p,c,u = f["poses"],f["control"],f["up"]
            assert p.shape==(241,7) and c.shape==(240,6) and u.shape==(12001,)
            assert all(np.isfinite(v).all() for v in f.values())
            check(p[0],baseline["poses"][0])
            check(p[0],a[f"{seed}_memory_poses"][0])
            check(p[:,0],np.arange(241)*.05)
            check(p[:,6],u[::50])
            assert not p[:,1].any() and not c[:,1].any() and f["peak"]==0
            for key in ("offsets","joints"):
                check(f[key],baseline[key]+(np.pi if mode=="opposite" else 0))
            walk = c[:,3]
            np.testing.assert_array_equal(f["counts"],500*walk)
            check(c[:,0],np.cumsum(walk)*.05)
            dy = rotation(p)
            stable = u.min()>=.8
            validation.append([seed,mode,u.min(),stable,walk.sum()*50,f["counts"].sum(),
                               f["peak"].item(),len(f["events"]),dy.sum()])
            if mode!="matched":
                assert (walk==1).all()
                changes = dy.reshape(12,20).sum(1)
                for k,v in enumerate(changes):
                    seconds.append([mode,k,k+1,v,k>0])
                rate = changes[1:].mean()
                n = (changes[1:]>0).sum()
                displacement = np.linalg.norm(p[-1,2:4]-p[20,2:4])
                controls.append([mode,rate,n,displacement,u.min(),stable and rate>=.1 and n>=9])
                continue
            original = a[f"{seed}_memory_control"]
            np.testing.assert_array_equal(walk,original[:,3])
            check(c[:,0],original[:,0])
            for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
                prefix = f"{seed}_{i}_zero_"
                h = b[prefix+"control"]
                check(c[i:z,0],h[:,0])
                np.testing.assert_array_equal(walk[i:z],h[:,3])
                inherited = rotation(b[prefix+"poses"])
                r = prior.loc[(seed,j)]
                assert r.side==side and walk[i:z].sum()*50==r.walking_ms
                check(inherited.sum(),r.rightward)
                idx = np.flatnonzero(walk[i:z])
                start = np.nan
                neutral = old = np.nan
                if len(idx)>=2:
                    start = idx[0]+1
                    neutral = dy[i+start:z].sum()
                    old = inherited[start:].sum()
                    check(old,r.post_right)
                else:
                    assert pd.isna(r.post_right)
                turns.append([seed,j,side,r.walking_ms,dy[i:z].sum(),inherited.sum(),
                              start*50,neutral,old,old-neutral,b[prefix+"up"].min()])
    v = pd.DataFrame(validation,columns="seed mode min_up stable walking_ms ticks peak corrections right".split())
    t = pd.DataFrame(turns,columns="seed epoch side walking_ms full_neutral full_inherited start_ms neutral inherited extra inherited_up".split())
    post = t.dropna(subset=["neutral"])
    assert len(v)==18 and len(t)==135 and post.groupby("side").size().to_dict()=={-1:65,1:64}
    ok = v.loc[v["mode"]=="matched","stable"].all() and t.inherited_up.min()>=.8
    cols = ["neutral","inherited","extra"]
    hist = post.groupby("seed")[cols].median()
    byside = post.groupby("side")[cols].median()
    lo,hi = bootstrap(post)
    gates = []
    for metric,sign in [("neutral",1),("extra",1),("extra",-1)]:
        pooled = sign*post[metric].median()
        left,right = sign*byside.loc[1,metric],sign*byside.loc[-1,metric]
        count = (sign*hist[metric]>0).sum()
        magnitude = min(left,right)>=.05 if metric=="neutral" else pooled>=.05 and min(left,right)>0
        gates.append([metric,sign,pooled,left,right,count,ok and magnitude and count>=12])
    return dict(validation=v,turns=t,histories=hist.reset_index(),sides=byside.reset_index(),
        seconds=pd.DataFrame(seconds,columns="mode start_s end_s right scored".split()),
        controls=pd.DataFrame(controls,columns="mode rad_per_s right_seconds displacement_mm min_up passed".split()),
        interval=pd.DataFrame([dict(extra=post.extra.median(),low=lo,high=hi)]),
        gates=pd.DataFrame(gates,columns="metric sign median left right histories passed".split()))


if __name__=="__main__":
    data = {}
    for seed in SEEDS:
        for mode in runs(seed):
            with np.load(path(106,seed,mode)) as f:
                data[seed,mode] = dict(f)
    frames = analyze(data)
    np.savez_compressed(BASE+"body.npz",**{f"{s}_{m}_{k}":x for (s,m),f in data.items() for k,x in f.items()})
    for key,d in frames.items():
        d.to_csv(BASE+key+".csv",index=False)
        if key not in ("turns","histories"):
            print(d.to_string(index=False))
