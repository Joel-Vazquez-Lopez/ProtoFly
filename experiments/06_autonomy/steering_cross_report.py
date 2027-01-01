"""Verify actual waveforms and score the A107 two-by-two comparison."""
import numpy as np
import pandas as pd
from steering_cross import ARMS, BASE, SEEDS, path, schedule

CELLS = ("N0","NF","H0","HF","NFsoft","H0soft")


def check(x,y,tol=1e-7):
    np.testing.assert_allclose(x,y,atol=tol,rtol=0,equal_nan=False)


def verify(data):
    prior = pd.read_csv("docs/phase2-a106-turns.csv").set_index(["seed","epoch"])
    rows = []
    with np.load("docs/phase2-a104-body.npz") as abrupt, np.load("docs/phase2-a105-body.npz") as fade, \
         np.load("docs/phase2-a106-body.npz") as neutral, np.load("docs/phase2-a81-memory.npz") as original:
        for seed in SEEDS:
            f = data[seed]
            n = {k:neutral[f"{seed}_matched_{k}"] for k in ("poses","control","up")}
            h = {k:original[f"{seed}_memory_{k}"] for k in n}
            for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
                prefix = f"{seed}_{i}_"
                ref = prior.loc[(seed,j)]
                assert ref.side==side
                for field in ("controller","contacts","integration"):
                    for archive in (abrupt,fade):
                        check(f[f"{i}_H_{field}"],archive[prefix+field])
                wave = fade[prefix+"zero_sent"]
                u = np.minimum(np.arange(1,len(wave)+1)/100,1.)
                a = u**2*(3-2*u)
                assert not wave[500:].any()
                expected = dict(N0=np.zeros_like(wave),H0=np.zeros_like(wave),NF=wave,HF=wave,
                                NFsoft=a*wave,H0soft=(1-a)*wave,original=fade[prefix+"original_sent"])
                walk = n["control"][i:z,3]
                assert len(wave)==500*walk.sum()==10*ref.walking_ms
                active = np.flatnonzero(walk)
                start = active[0]+1 if len(active)>=2 else None
                if start is not None:
                    assert 50*start==ref.start_ms
                row = dict(seed=seed,epoch=j,side=side,walking_ms=ref.walking_ms)
                for arm in (*CELLS,"original"):
                    source,key = f,f"{i}_{arm}_"
                    if arm in ("H0","HF"):
                        source = abrupt if arm=="H0" else fade
                        key = prefix+"zero_"
                    p,c,up,s = [source[key+k] for k in ("poses","control","up","sent")]
                    assert all(np.isfinite(v).all() for v in (p,c,up,s))
                    check(s,expected[arm],1e-10)
                    np.testing.assert_array_equal(c[:,3],walk)
                    check(c[:,0],n["control"][i:z,0])
                    baseline = n if arm.startswith("N") else h
                    idx = i*50 if baseline is n else i*50-1
                    check(p[0],baseline["poses"][i])
                    check(up[0],baseline["up"][idx])
                    check(p[:,6],up[::50])
                    if arm in ("original","N0") or len(active)==0:
                        check(p,baseline["poses"][i:z+1])
                        check(c,baseline["control"][i:z])
                        check(up,baseline["up"][idx:idx+50*(z-i)+1])
                    if arm=="original":
                        continue
                    yaw = -np.diff(np.unwrap(p[:,5]))
                    row[arm+"_full"] = yaw.sum()
                    row[arm+"_up"] = up.min()
                    row[arm+"_jump"] = c[:,2].max()
                    row[arm] = yaw[start:].sum() if start is not None else np.nan
                check(row["N0_full"],ref.full_neutral)
                check(row["HF_full"],ref.full_inherited)
                if start is not None:
                    check(row["N0"],ref.neutral)
                    check(row["HF"],ref.inherited)
                rows.append(row)
    t = pd.DataFrame(rows)
    assert len(t)==135 and (t.walking_ms>0).sum()==133 and t.N0.count()==129
    return t


def effects(t,soft):
    suffix = "soft" if soft else ""
    n,f,h,b = t.N0,t["NF"+suffix],t["H0"+suffix],t.HF
    d = t[["seed","epoch","side"]].copy()
    d["state_zero"] = h-n
    d["state_fade"] = b-f
    d["fade_neutral"] = f-n
    d["fade_inherited"] = b-h
    d["state"] = (d.state_zero+d.state_fade)/2
    d["fade"] = (d.fade_neutral+d.fade_inherited)/2
    d["interaction"] = d.fade_inherited-d.fade_neutral
    d["state_minus_fade"] = d.state-d.fade
    check(d.state+d.fade,b-n,1e-10)
    check(d.interaction,d.state_fade-d.state_zero,1e-10)
    return d


def intervals(d,draws):
    values = d.iloc[:,3:].to_numpy()
    groups = [np.flatnonzero(d.seed==seed) for seed in SEEDS]
    samples = np.array([np.median(values[np.concatenate([groups[k] for k in draw])],axis=0)
                        for draw in draws])
    return np.percentile(samples,[2.5,97.5],axis=0).T


def analyze(data):
    t = verify(data)
    exposed = t[t.walking_ms>0]
    post = t[t.walking_ms>=100]
    stable = t[[arm+"_up" for arm in CELLS]].min().min()>=.8
    jumps,summary = [],[]
    for arm in CELLS:
        summary.append([arm,t[arm+"_full"].median(),post[arm].median(),
                        t[arm+"_up"].min(),exposed[arm+"_jump"].median()])
    for cross,native in [("NF","N0"),("H0","HF")]:
        soft = exposed[cross+"soft_jump"]
        ratio = soft.median()/exposed[native+"_jump"].median()
        count = (soft<exposed[cross+"_jump"]).sum()
        jumps.append([cross,ratio,count,len(soft),stable and ratio<=1.25 and count>=.9*len(soft)])
    valid = all(x[-1] for x in jumps)
    draws = np.random.default_rng(707000).integers(16,size=(10000,16))
    contrasts,history,stats = [],[],[]
    for mode in ("exact","smooth"):
        d = effects(post,mode=="smooth")
        contrasts.append(d.assign(mode=mode))
        hist = d.groupby("seed")[list(d.columns[3:])].median()
        history.append(hist.reset_index().assign(mode=mode))
        sides = d.groupby("side").median()
        for metric,(lo,hi) in zip(d.columns[3:],intervals(d,draws)):
            median = d[metric].median()
            left,right = sides.loc[1,metric],sides.loc[-1,metric]
            pos,neg = (hist[metric]>0).sum(),(hist[metric]<0).sum()
            direction = 0
            if stable and (mode=="exact" or valid):
                if median>=.05 and min(left,right)>0 and pos>=12:
                    direction = 1
                if median<=-.05 and max(left,right)<0 and neg>=12:
                    direction = -1
            stats.append([mode,metric,median,left,right,pos,neg,lo,hi,direction])
    stats = pd.DataFrame(stats,columns="mode metric median left right positive negative low high direction".split())
    both = stats.groupby("metric").direction.sum()
    gates = {k:int(v/2) for k,v in both.items() if k in ("state","fade","interaction","state_minus_fade")}
    larger = "unresolved"
    if gates["state_minus_fade"]==1 and gates["state"]==1:
        larger = "state"
    if gates["state_minus_fade"]==-1 and gates["fade"]==1:
        larger = "fade"
    return dict(turns=t,contrasts=pd.concat(contrasts,ignore_index=True),
        histories=pd.concat(history,ignore_index=True),stats=stats,
        summary=pd.DataFrame(summary,columns="arm full post min_up median_jump".split()),
        jumps=pd.DataFrame(jumps,columns="cross ratio lower exposed passed".split()),
        gates=pd.DataFrame([dict(stable=stable,smooth=valid,**gates,larger=larger)]))


if __name__=="__main__":
    data = {}
    for seed in SEEDS:
        data[seed] = {}
        for history in ARMS:
            with np.load(path(107,seed,history)) as f:
                data[seed].update(dict(f))
    frames = analyze(data)
    np.savez_compressed(BASE+"body.npz",**{f"{s}_{k}":v for s in SEEDS for k,v in data[s].items()})
    for key,d in frames.items():
        d.to_csv(BASE+key+".csv",index=False)
        if key in ("stats","summary","jumps","gates"):
            print(d.to_string(index=False))
