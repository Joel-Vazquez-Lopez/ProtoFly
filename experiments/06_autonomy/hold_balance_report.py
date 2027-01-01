"""Verify matched physical starts and score A109 paired interventions."""
import numpy as np
import pandas as pd
from hold_balance import ARMS, BASE, SEEDS, path, schedule

METRICS = ["hold_native","hold_suppressed","balance_native","balance_retargeted",
           "hold","balance","joint","remaining","interaction","hold_minus_balance"]


def check(x,y):
    np.testing.assert_allclose(x,y,atol=1e-7,rtol=0,equal_nan=False)


def verify_seed(seed,f,ref,archive):
    assert all(np.isfinite(v).all() for v in f.values())
    assert len(np.unique(f["indices"]))==42
    rows,holds,shams = [],[],[]
    for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
        r = ref.loc[(seed,j)]
        assert r.side==side
        walk = f[f"{i}_N_native_control"][:,3].astype(bool)
        assert walk.sum()*50==r.walking_ms
        active = np.flatnonzero(walk)
        start = active[0]+1 if len(active)>=2 else z-i
        pause = ~walk[start:]
        starts = np.flatnonzero(pause & ~np.r_[False,pause[:-1]]) if len(pause) else []
        sham = dict(seed=seed,epoch=j,side=side,walking_ms=r.walking_ms)
        for arm in (ARMS if len(active)>=2 else ["native"]):
            use = arm if len(starts) else {"retarget":"native","both":"suppress"}.get(arm,arm)
            row = dict(seed=seed,epoch=j,side=side,arm=arm,source=use,pause_ms=50*pause.sum(),
                       walking_ms=r.walking_ms,start_ms=start*50)
            targets = {}
            for h,old in [("N","N0"),("H","H0soft")]:
                base = f"{i}_{h}_"
                key = base+use+"_"
                original = f"{seed}_{i}_{old}_"
                p,c,u,s,t,m = [f[key+k] for k in ("poses","control","up","sent","holds","metrics")]
                assert p.shape==(z-i+1,7) and len(u)==50*(z-i)+1
                check(p[:,6],u[::50])
                np.testing.assert_array_equal(c[:,3],walk)
                check(c[:,0],f[f"{i}_N_native_control"][:,0])
                np.testing.assert_array_equal(s,archive[original+"sent"])
                assert not s[100:].any() and len(s)==walk.sum()*500
                check(c[:,:2],f[base+"native_control"][:,:2])
                np.testing.assert_array_equal(p[:start+1],f[base+"native_poses"][:start+1])
                np.testing.assert_array_equal(u[:start*50+1],f[base+"native_up"][:start*50+1])
                yaw = -np.diff(np.unwrap(p[:,5]))
                if arm=="native":
                    for k,x in [("poses",p),("control",c),("up",u)]:
                        check(x,archive[original+k])
                    check(yaw.sum(),r[old+"_full"])
                    sham[h+"_full"] = yaw.sum()
                    sham[h+"_up"] = u.min()
                    if len(active)>=2:
                        check(yaw[start:].sum(),r[old])
                assert len(t)==len(starts) and (m>=0).all()
                if arm in ("suppress","both"):
                    assert m[1]==m[2]==0
                targets[h] = t
                row[h] = yaw[start:].sum()
                row[h+"_up"] = u.min()
                row[h+"_jump"],row[h+"_leg_ticks"],row[h+"_peak_offset"] = m
                row[h+"_retarget"] = np.max(abs(t[:,1]-t[:,0]),initial=0.) if arm in ("retarget","both") else 0.
            for k,offset in enumerate(starts):
                n,b = targets["N"][k],targets["H"][k]
                holds.append([seed,j,side,arm,(start+offset)*50,np.max(abs(n[0]-b[0])),
                              np.max(abs(n[1]-n[0])),np.max(abs(b[1]-b[0]))])
            if len(active)>=2:
                row["gap"] = row["H"]-row["N"]
                rows.append(row)
        shams.append(sham)
    return rows,holds,shams


def contrasts(t):
    native = t[t.arm=="native"]
    d = native[["seed","epoch","side","pause_ms"]].copy().reset_index(drop=True)
    d["corrected"] = (native.N_leg_ticks+native.H_leg_ticks).to_numpy()>0
    for value,prefix in [("gap",""),("N","N_"),("H","H_")]:
        a,b,c,e = [t.loc[t.arm==arm,value].to_numpy() for arm in ARMS]
        g = dict(hold_native=a-b,hold_suppressed=c-e,balance_native=a-c,
                 balance_retargeted=b-e,hold=((a-b)+(c-e))/2,balance=((a-c)+(b-e))/2,
                 joint=a-e,remaining=e,interaction=(a-b)-(c-e),hold_minus_balance=c-b)
        check(g["joint"],g["hold"]+g["balance"])
        check(g["interaction"],g["balance_native"]-g["balance_retargeted"])
        for key,x in g.items():
            d[prefix+key] = x
    for key in METRICS:
        check(d[key],d["H_"+key]-d["N_"+key])
    assert (d.loc[d.pause_ms==0,"hold"]==0).all()
    return d


def summarize(d,panel):
    cols = [p+k for p in ("","N_","H_") for k in METRICS]
    h = d.groupby("seed")[cols].median()
    if not len(h):
        return [],h
    groups = [np.flatnonzero(d.seed==seed) for seed in h.index]
    draws = np.random.default_rng(709000).integers(len(h),size=(10000,len(h)))
    x = d[cols].to_numpy()
    samples = np.array([np.median(x[np.concatenate([groups[k] for k in draw])],axis=0) for draw in draws])
    bounds = np.percentile(samples,[2.5,97.5],axis=0).T
    sides = d.groupby("side")[cols].median().reindex([1,-1])
    rows = []
    for key,(lo,hi) in zip(cols,bounds):
        val = d[key].median()
        left,right = sides[key]
        pos,neg = (h[key]>0).sum(),(h[key]<0).sum()
        direction = 0
        covered = len(h)>=12 and d.side.nunique()==2
        if covered and val>=.05 and left>0 and right>0 and pos>=.75*len(h):
            direction = 1
        if covered and val<=-.05 and left<0 and right<0 and neg>=.75*len(h):
            direction = -1
        rows.append([panel,key,len(d),val,left,right,len(h),pos,neg,lo,hi,covered,direction])
    return rows,h


def analyze(data):
    rows,holds,shams = [],[],[]
    ref = pd.read_csv("docs/phase2-a107-turns.csv").set_index(["seed","epoch"])
    with np.load("docs/phase2-a107-body.npz") as archive:
        for seed in SEEDS:
            a,b,c = verify_seed(seed,data[seed],ref,archive)
            rows.extend(a)
            holds.extend(b)
            shams.extend(c)
    assert len(rows)==129*4 and len(shams)==135
    t = pd.DataFrame(rows)
    d = contrasts(t)
    stats,hist = [],[]
    paused,corrected = d.pause_ms>0,d.corrected
    for panel,g in [("all",d),("pause",d[paused]),("correction",d[corrected])]:
        entries,h = summarize(g,panel)
        stats.extend(entries)
        hist.append(h.reset_index().assign(panel=panel))
    stats = pd.DataFrame(stats,columns="panel metric n median left right histories positive negative low high covered direction".split())
    summary,jumps = [],[]
    for arm,mask in zip(ARMS,[np.ones(len(d),bool),paused,corrected,paused|corrected]):
        g = t[t.arm==arm].reset_index(drop=True)
        a = t[t.arm=="native"].reset_index(drop=True)
        summary.append([arm,g.N.median(),g.H.median(),g.gap.median(),g.N_up.min(),g.H_up.min(),
                        g.N_leg_ticks.sum(),g.H_leg_ticks.sum(),g.N_retarget.max(),g.H_retarget.max()])
        if arm=="native":
            continue
        for h in ["N","H"]:
            original = a.loc[mask,h+"_jump"].median()
            step = g.loc[mask,h+"_jump"].median()
            jumps.append([arm,h,mask.sum(),original,step,step/original if original else np.nan,
                          mask.sum()>0 and step<=1.25*original])
    jumps = pd.DataFrame(jumps,columns="arm history exposed native median ratio passed".split())
    stable = min(t.N_up.min(),t.H_up.min())>=.8
    valid = stable and jumps.passed.all()
    scores = stats.set_index(["panel","metric"])
    def sign(panel,key):
        if not valid or (panel,key) not in scores.index or not scores.loc[(panel,key),"covered"]:
            return None
        return scores.loc[(panel,key),"direction"]
    decisions = {}
    for key,panel in [("hold","pause"),("balance","correction")]:
        full,subset = sign("all",key),sign(panel,key)
        decisions[key] = "unresolved" if None in (full,subset) else (
            "positive" if full==subset==1 else "negative" if full==subset==-1 else "below criterion")
    larger = "unresolved"
    for key,direction in [("hold",1),("balance",-1)]:
        if decisions[key]=="positive" and sign("all","hold_minus_balance")==direction:
            larger = key
    gates = dict(stable=stable,jumps=jumps.passed.all(),**decisions,larger=larger,
                 joint=sign("all","joint"),remaining=sign("all","remaining"),interaction=sign("all","interaction"))
    return dict(turns=t,contrasts=d,stats=stats,histories=pd.concat(hist,ignore_index=True),
        shams=pd.DataFrame(shams),jumps=jumps,gates=pd.DataFrame([gates]),
        summary=pd.DataFrame(summary,columns="arm N H gap N_up H_up N_leg_ticks H_leg_ticks N_retarget H_retarget".split()),
        holds=pd.DataFrame(holds,columns="seed epoch side arm ms target_difference N_error H_error".split()))


if __name__=="__main__":
    data = {}
    for seed in SEEDS:
        with np.load(path(109,seed,"hold")) as f:
            data[seed] = dict(f)
    frames = analyze(data)
    np.savez_compressed(BASE+"body.npz",**{f"{s}_{k}":v for s in SEEDS for k,v in data[s].items()})
    for key,d in frames.items():
        d.to_csv(BASE+key+".csv",index=False)
        if key in ("gates","summary","jumps"):
            print(d.to_string(index=False))
    print(frames["stats"].query("metric in @METRICS and (panel=='all' or metric in ['hold','balance'])").to_string(index=False))
