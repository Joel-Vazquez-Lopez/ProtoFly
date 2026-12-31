"""A100 archive reanalysis. Validate physics before attributing any effects."""
import numpy as np
import pandas as pd
from yaw_torque import BASE, path, schedule, SEEDS, LEGS


def verify(seed,f):
    legs,other,H,samples,checks = [f[k] for k in ("legs","other","momentum","samples","checks")]
    assert all(np.isfinite(v).all() for v in [legs,other,H,samples,checks])
    n = len(legs)
    t = schedule(seed)
    assert n==50*(t[-3][1]-t[1][0]) and len(H)==n+1
    assert (legs[:,:,5:]>=0).all()
    np.testing.assert_allclose(legs[:,:,2:5].sum(2),legs[:,:,5]-legs[:,:,6],atol=1e-12)
    np.testing.assert_array_equal(checks[:,0],np.arange(t[1][0],t[-3][1])*500)
    tick,leg,x,y,fx,fy,couple = samples.T
    z = np.zeros((len(checks),7))
    np.add.at(z,((tick//500-t[1][0]).astype(int),leg.astype(int)),x*fy-y*fx+couple)
    np.testing.assert_allclose(z[:,:6],checks[:,2:],atol=1e-8,rtol=1e-8)
    gross = legs[:,:,5:].sum()
    assert gross>0
    assert (other[:,5]>=0).all() and (other[:,5]<=legs[:,:,5:].sum((1,2))+1e-12).all()
    impulse = legs[:,:,2:5].sum((1,2))+other[:,[0,2,3,4]].sum(1)
    result = dict(seed=seed,ms=n,gross=gross,constraint_error=other[:,6].sum(),
                  force_max=checks[:,1].max(),nonleg_abs=abs(other[:,0]).sum(),
                  actuator_abs=abs(other[:,2]).sum(),passive_abs=abs(other[:,3]).sum(),
                  applied_abs=abs(other[:,4]).sum())
    for step in (1,50):
        dh = np.diff(H[::step])
        err = impulse.reshape(-1,step).sum(1)-dh
        result[f"error_{step}"] = abs(err).sum()
        result[f"change_{step}"] = abs(dh).sum()
        result[f"peak_error_{step}"] = abs(err).max()
    return result


def validation(data):
    rows = []
    with np.load("docs/phase2-a81-memory.npz") as ref:
        for seed in SEEDS:
            f = data[seed]
            for k in ["poses","control","up"]:
                np.testing.assert_allclose(f[k],ref[f"{seed}_memory_{k}"],atol=1e-7,rtol=0)
            rows.append(verify(seed,f))
    h = pd.DataFrame(rows)
    agg = h.sum()
    checks = []
    for key,num,den,limit in [("constraint","constraint_error","gross",.01),
                              ("momentum_1","error_1","change_1",.10),
                              ("momentum_50","error_50","change_50",.15)]:
        h[key] = h[num]/h[den]
        checks.append((key,agg[num]/agg[den],limit,agg[num]/agg[den]<=limit))
    return dict(validation=h,checks=pd.DataFrame(checks,columns=["measure","observed","limit","passed"]))


def summarize(legs,other,side):
    positive,negative = legs[:,:,5:].sum((0,1))
    gross = positive+negative
    return dict(gross=gross,signed=side*(positive-negative),
                cancellation=other[:,5].sum()/gross if gross else np.nan,
                drive=side*(positive-negative)/gross if gross else np.nan)


def analyze(data):
    frames = validation(data)
    if not frames["checks"].passed.all():
        return frames
    rows,contrib = [],[]
    for seed in SEEDS:
        f = data[seed]
        leg,other,H = f["legs"],f["other"],f["momentum"]
        yaw = np.unwrap(f["poses"][:,5])
        plan = schedule(seed)
        start = plan[1][0]
        for j,(i,z,side,*_) in enumerate(plan[1:-2],1):
            lo,hi = (i-start)*50,(z-start)*50
            walk = np.repeat(f["control"][i:z,3].astype(bool),50)
            L,O = leg[lo:hi],other[lo:hi]
            turn = side*(yaw[z]-yaw[i])
            early = side*(yaw[i+2]-yaw[i])
            r = dict(seed=seed,epoch=j,side=side,correct=turn>0,yaw=turn,early_yaw=early,
                     ms=hi-lo,walking_ms=walk.sum(),initial_H=side*H[lo],final_H=side*H[hi])
            for name,portion in [("all",slice(None)),("early",slice(0,100)),("later",slice(100,None)),
                                 ("walking",walk),("stopped",~walk)]:
                l,o = L[portion],O[portion]
                for k,v in summarize(l,o,side).items():
                    r[name+"_"+k] = v
                helpful,opposing = l[:,:,5:].sum(0).T[::side]
                for ix,label in enumerate(LEGS):
                    contrib.append([seed,j,side,turn>0,name,len(l),label,helpful[ix],opposing[ix],
                        helpful[ix]-opposing[ix],side*l[:,ix,2].sum(),side*l[:,ix,3].sum(),side*l[:,ix,4].sum()])
                if name=="all":
                    winner = np.flatnonzero(opposing==opposing.max())
                    r["dominant"] = LEGS[winner[0]] if len(winner)==1 and opposing.max()>0 else "none"
            rows.append(r)
    d = pd.DataFrame(rows)
    legs = pd.DataFrame(contrib,columns="seed epoch side correct portion ms leg helpful opposing signed xFy minus_yFx couple".split())
    checks,gaps = [],[]
    for metric,sign in [("all_cancellation",1),("early_drive",-1)]:
        def gap(g):
            return sign*(g.loc[~g.correct,metric].median()-g.loc[g.correct,metric].median())
        diff = []
        for s,g in d.groupby("seed"):
            val = gap(g)
            gaps.append([metric,s,val])
            if np.isfinite(val):
                diff.append(val)
        left,right = [gap(d[d.side==side]) for side in [1,-1]]
        count = sum(x>0 for x in diff)
        pooled = gap(d)
        checks.append([metric,pooled,left,right,len(diff),count,
                       pooled>=.10 and min(left,right)>0 and len(diff)>=8 and count>=.75*len(diff)])
    misses = d[~d.correct]
    dominance = []
    for label in LEGS:
        values = [g.dominant.eq(label).sum() for g in (misses,misses[misses.side==1],misses[misses.side==-1])]
        n,a,b = values
        dominance.append([label,n,a,b,2*n>=len(misses) and 3*a>=(misses.side==1).sum() and 3*b>=(misses.side==-1).sum()])
    agg = legs.groupby(["side","correct","portion","leg"])[["ms","helpful","opposing","signed"]].sum().reset_index()
    frames.update(turns=d,legs=legs,summary=agg,
        gates=pd.DataFrame(checks,columns="measure gap left right histories positive passed".split()),
        differences=pd.DataFrame(gaps,columns="measure seed gap".split()),
        dominance=pd.DataFrame(dominance,columns="leg total left right passed".split()))
    return frames


def publish():
    data = {}
    for seed in SEEDS:
        with np.load(path(100,seed,"torque")) as f:
            data[seed] = dict(f)
    frames = analyze(data)
    np.savez_compressed(BASE+"body.npz",**{f"{s}_{k}":x for s in SEEDS for k,x in data[s].items()})
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv",index=False)
    print(frames["checks"].to_string(index=False))
    if "turns" in frames:
        print(frames["gates"].to_string(index=False))
        print(frames["dominance"].to_string(index=False))
        d = frames["turns"]
        print(d.groupby(["side","correct"])[["all_cancellation","early_cancellation","later_cancellation","early_drive","early_yaw"]].median())
        print(pd.crosstab(d.early_yaw>0,d.correct))


if __name__=="__main__":
    publish()
