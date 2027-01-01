"""A111. Verify placement delivery before attributing a drift change."""
import numpy as np
import pandas as pd
from front_placement import BASE, PATTERNS, SEEDS, path, solve
from noisy import schedule

ACTIVE = list(PATTERNS)[1:]


def check(x,y,tol=1e-7):
    np.testing.assert_allclose(x,y,atol=tol,rtol=0,equal_nan=False)


def reference():
    return pd.read_csv("docs/phase2-a110-turns.csv").set_index(["seed","epoch"])


def verify(seed,h,f,archive,prior):
    assert all(np.isfinite(v).all() for v in f.values())
    rows,feet,checks = [],[],[]
    for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
        sham = f"{i}_sham_"
        old = f"{seed}_{i}_"
        for key in ("poses","control","sent","up"):
            check(f[sham+key],archive[old+key])
        c = f[sham+"control"]
        active = np.flatnonzero(c[:,3])
        if len(active)<2:
            assert (seed,j) not in prior.index
            continue
        r = prior.loc[(seed,j)]
        start = active[0]+1
        phase = round(c[start-1,0]/.05)%2
        walk = np.repeat(c[start:,3].astype(bool),50)
        ticks = np.flatnonzero(walk)
        assert r.side==side and phase==r.phase and len(ticks)==r.walking_ms
        plans = f[f"{i}_plans"]
        assert len(plans)==min(2,len(active)-1)
        for k,plan in enumerate(plans):
            leg = int(plan[0])
            assert leg==(0 if (k+phase)%2 else 3)
            assert len(np.unique(plan[1:8]))==7
            v,goal,jac = plan[8:15],plan[15:18],plan[18:].reshape(3,7)
            check(v,solve(jac,goal),1e-12)
            check(np.linalg.norm(goal),.03)
            assert abs(v).max()<=.04 and goal[2]==0
        baseline = f[sham+"trace"]
        a = archive[old+"trace"]
        check(baseline[:,:6],a[:,:,11])
        check(baseline[:,6:8],a[:,[0,3],8])
        check(baseline[:,8:],a[:,[0,3],:][:,:,[15,17]].sum(1))
        for arm,signs in PATTERNS.items():
            key = f"{i}_{arm}_"
            p,c2,u,s,t,e = [f[key+name] for name in ("poses","control","up","sent","trace","checks")]
            np.testing.assert_array_equal(s,f[sham+"sent"])
            assert not s[500:].any()
            np.testing.assert_array_equal(c2[:,[0,1,3]],c[:,[0,1,3]])
            np.testing.assert_array_equal(p[:start+1],f[sham+"poses"][:start+1])
            np.testing.assert_array_equal(u[:start*50+1],f[sham+"up"][:start*50+1])
            check(p[:,6],u[::50])
            assert e[1]>0 and e[0]/e[1]<=.01
            checks.append([seed,j,h,arm,*e,e[0]/e[1]])
            assert t.shape==(len(walk),10) and t[:,:6].min()>=0 and t[:,:6].max()<=1
            right = -np.diff(np.unwrap(p[start:,5]))
            if arm=="sham":
                check(right.sum(),r[h])
            late = right[active[2]-start+1:].sum() if len(ticks)>100 else np.nan
            distance = np.linalg.norm(np.diff(p[start:,2:4],axis=0),axis=1).sum()
            moment,lateral = t[ticks[:100],8:].mean(0)
            rows.append([seed,j,side,phase,h,arm,len(ticks),right.sum(),late,u.min(),
                         c2[start:,2].max(),distance,t[:,:6].mean(),moment,lateral])
            if arm=="sham":
                continue
            for k,plan in enumerate(plans):
                leg = int(plan[0])
                col = 6+leg//3
                sign = signs[leg//3]
                delta = sign*(t[:,col]-baseline[:,col])
                shift = delta[ticks[50*k+45:50*k+50]].mean()
                candidates = ticks[50*k+40:50*k+71]
                hits = candidates[t[candidates,leg]>0]
                first = hits[0] if len(hits) else None
                contact = delta[first] if first is not None else np.nan
                feet.append([seed,j,h,arm,"LF" if leg==0 else "RF",k,sign,shift,contact,
                             first if first is not None else np.nan,abs(plan[8:15]).max()])
    return rows,feet,checks


def compare(t,feet,seed=711000):
    delivery,safety,pairs,summary = [],[],[],[]
    key = ["seed","epoch"]
    def section(arm,h):
        return t[(t.arm==arm)&(t.history==h)].set_index(key).sort_index()
    n0,h0 = [section("sham",h) for h in "NH"]
    for arm in ACTIVE:
        n,b = [section(arm,h) for h in "NH"]
        for h,g,base in [("N",n,n0),("H",b,h0)]:
            for leg in ("LF","RF"):
                f = feet[(feet.arm==arm)&(feet.history==h)&(feet.leg==leg)]
                swing = f.swing.median()
                contact = f.contact.median() if f.contact.notna().any() else np.nan
                coverage = f.contact.notna().mean()
                delivery.append([arm,h,leg,len(f),swing,contact,f.contact.isna().sum(),
                                 coverage,swing>=.005 and contact>0 and coverage>=.75])
            low = g.min_up.min()
            loss = (base.min_up-g.min_up).median()
            jump,distance,support = [g[k].median()/base[k].median() for k in ("jump","distance","support")]
            safety.append([arm,h,low,loss,jump,distance,support,
                           low>=.8 and loss<=.01 and jump<=1.25 and distance>=.95 and support>=.95])
        p = b[["side","phase","walking_ms"]].copy()
        p["arm"] = arm
        for metric in ("yaw","late","moment","lateral"):
            p[metric] = (h0[metric]-n0[metric])-(b[metric]-n[metric])
        p["H_reduction"] = h0.yaw-b.yaw
        p["N_reduction"] = n0.yaw-n.yaw
        pairs.append(p.reset_index())
    delivery = pd.DataFrame(delivery,columns="arm history leg n swing contact missing coverage passed".split())
    safety = pd.DataFrame(safety,columns="arm history min_up loss jump_ratio path_ratio support_ratio passed".split())
    pairs = pd.concat(pairs,ignore_index=True)
    draws = np.random.default_rng(seed).integers(16,size=(10000,16))
    groups = [np.flatnonzero(n0.index.get_level_values("seed")==s) for s in SEEDS]
    x = np.column_stack([pairs[pairs.arm==arm].yaw for arm in ACTIVE])
    estimates = np.array([np.median(x[np.concatenate([groups[k] for k in draw])],axis=0) for draw in draws])
    bounds = np.percentile(estimates,[.625,99.375],axis=0).T
    for arm,(lo,hi) in zip(ACTIVE,bounds):
        g = pairs[pairs.arm==arm]
        n,b = [section(arm,h) for h in "NH"]
        left,right = [g[g.side==side].yaw.median() for side in [1,-1]]
        p0,p1 = [g[g.phase==phase].yaw.median() for phase in [0,1]]
        positives = (g.groupby("seed").yaw.median()>0).sum()
        torque_pos = (g.groupby("seed").moment.median()>0).sum()
        placement = delivery[delivery.arm==arm].passed.all()
        safe = safety[safety.arm==arm].passed.all()
        drift = (g.yaw.median()>=.05 and min(left,right,p0,p1,lo)>0 and positives>=12
                 and g.H_reduction.median()>=.05 and b.yaw.abs().median()<h0.yaw.abs().median()
                 and n.yaw.abs().median()<=n0.yaw.abs().median()+.02)
        mech = g.moment.median()>=.01 and torque_pos>=12 and g.lateral.median()>0
        summary.append(dict(arm=arm,reduction=g.yaw.median(),low=lo,high=hi,left=left,right=right,
                            phase0=p0,phase1=p1,positive=positives,H_reduction=g.H_reduction.median(),
                            N_reduction=g.N_reduction.median(),abs_H=b.yaw.abs().median(),abs_N=n.yaw.abs().median(),
                            moment=g.moment.median(),moment_histories=torque_pos,lateral=g.lateral.median(),
                            later_n=g.late.count(),later=g.late.median(),placement=placement,safe=safe,
                            drift=drift,torque=mech,benefit=placement and safe and drift,
                            mechanism=placement and safe and drift and mech))
    return dict(delivery=delivery,safety=safety,pairs=pairs,gates=pd.DataFrame(summary))


def analyze(data):
    rows,feet,checks = [],[],[]
    prior = reference()
    for h in "NH":
        with np.load(f"docs/phase2-a110-{h}.npz") as archive:
            for seed in SEEDS:
                a,b,c = verify(seed,h,data[h,seed],archive,prior)
                rows.extend(a)
                feet.extend(b)
                checks.extend(c)
    assert len(rows)==len(checks)==129*2*5
    t = pd.DataFrame(rows,columns="seed epoch side phase history arm walking_ms yaw late min_up jump distance support moment lateral".split())
    feet = pd.DataFrame(feet,columns="seed epoch history arm leg order sign swing contact first_ms max_offset".split())
    checks = pd.DataFrame(checks,columns="seed epoch history arm error gross nonleg force_error relative".split())
    assert t[t.arm=="sham"].min_up.min()>=.8
    return dict(turns=t,feet=feet,validation=checks,**compare(t,feet))


def load(archived):
    data = {}
    for h in "NH":
        if archived:
            with np.load(BASE+h+".npz") as f:
                for key in f.files:
                    s,k = key.split("_",1)
                    data.setdefault((h,int(s)),{})[k] = f[key]
        else:
            for seed in SEEDS:
                with np.load(path(111,seed,h)) as f:
                    data[h,seed] = dict(f)
    return data


if __name__=="__main__":
    data = load(False)
    frames = analyze(data)
    for h in "NH":
        np.savez_compressed(BASE+h+".npz",**{f"{s}_{k}":v for s in SEEDS for k,v in data[h,s].items()})
    for key,d in frames.items():
        d.to_csv(BASE+key+".csv",index=False)
        if key in ("delivery","safety","gates"):
            print(d.to_string(index=False))
