"""A108. Validate reciprocal velocity exchange and screen for impact artifacts."""
import numpy as np
import pandas as pd
from motion_cross import BASE, TIMES, SEEDS, path, schedule

METRICS = ["configuration_N","configuration_H","motion_N","motion_H",
           "configuration","motion","interaction","difference"]


def check(x,y,tol=1e-7):
    np.testing.assert_allclose(x,y,atol=tol,rtol=0,equal_nan=False)


def local(v,angle):
    c,s = np.cos(angle),np.sin(angle)
    return np.r_[c*v[0]+s*v[1],-s*v[0]+c*v[1],v[2:]]


def verify_seed(seed,f,ref,archive):
    assert all(np.isfinite(v).all() for v in f.values())
    rows,forces,shams = [],[],[]
    for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
        r = ref.loc[(seed,j)]
        assert r.side==side
        walk = f[f"{i}_N_sham_control"][:,3]
        assert walk.sum()*50==r.walking_ms
        active = np.flatnonzero(walk)
        eligible = len(active)>=2
        start = active[0]+1 if eligible else None
        values = {}
        sham = dict(seed=seed,epoch=j,side=side,walking_ms=r.walking_ms)
        for h,old in [("N","N0"),("H","H0soft")]:
            base = f"{seed}_{i}_{old}_"
            for arm in (("sham",*TIMES) if eligible else ("sham",)):
                k = f"{i}_{h}_{arm}_"
                p,c,u,s = [f[k+label] for label in ("poses","control","up","sent")]
                assert p.shape==(z-i+1,7) and len(u)==50*(z-i)+1
                check(p[:,6],u[::50])
                check(c[:,0],f[f"{i}_N_sham_control"][:,0])
                np.testing.assert_array_equal(c[:,3],walk)
                np.testing.assert_array_equal(s,archive[base+"sent"])
                assert not s[100:].any()
                yaw = -np.diff(np.unwrap(p[:,5]))
                if arm=="sham":
                    for label,x in [("poses",p),("control",c),("up",u)]:
                        check(x,archive[base+label])
                    check(yaw.sum(),r[old+"_full"])
                    sham[h+"_full"] = yaw.sum()
                    sham[h+"_min_up"] = u.min()
                    if eligible:
                        check(yaw[start:].sum(),r[old])
                else:
                    before = 0 if arm=="early" else start
                    key = f"{i}_{h}_sham_"
                    check(p[:before+1],f[key+"poses"][:before+1])
                    check(u[:before*50+1],f[key+"up"][:before*50+1])
                    check(c[:,:2],f[key+"control"][:,:2])
                if eligible:
                    values[h,arm] = (yaw[start:].sum(),u.min())
        shams.append(sham)
        if not eligible:
            continue
        for timing in TIMES:
            row = dict(seed=seed,epoch=j,side=side,timing=timing,walking_ms=r.walking_ms,
                       start_ms=start*50,clean=True)
            traces = {}
            for h in "NH":
                for arm in ("sham",timing):
                    x = f[f"{i}_{h}_{arm}_{timing}_force"]
                    assert x.shape==(50,) and (x>=0).all()
                    traces[h,arm] = (x.mean(),x.max())
            limits = np.maximum(1,np.maximum(traces["N","sham"],traces["H","sham"]))*[2,3]
            for h,other in [("N","H"),("H","N")]:
                k = f"{i}_{h}_{timing}_"
                donor = f"{i}_{other}_{timing}_"
                yaw,tau = f[k+"frame"]
                angle,phase = f[donor+"frame"]
                check(tau,phase,1e-10)
                row["gait_time"] = tau
                if timing=="late":
                    check(tau,f[f"{i}_{h}_sham_control"][start-1,0])
                else:
                    check(tau,f[f"{i}_{h}_sham_control"][0,0]-.05*walk[0])
                before,after = f[k+"velocity"]
                check(local(after,yaw),local(f[donor+"velocity"][0],angle))
                # Free-root quaternion in w,x,y,z order.
                w,x,y,q = f[k+"position"][3:7]
                check(np.exp(1j*yaw),np.exp(1j*np.arctan2(2*(w*q+x*y),1-2*(y*y+q*q))))
                a,b = traces[h,"sham"]
                c,d = traces[h,timing]
                flag = c>limits[0] or d>limits[1]
                forces.append([seed,j,side,timing,h,a,b,c,d,*limits,flag])
                row["clean"] &= not flag
                row[h+h],row[h+h+"_up"] = values[h,"sham"]
                row[h+other],row[h+other+"_up"] = values[h,timing]
            rows.append(row)
    return rows,forces,shams


def effects(t):
    t = t.copy()
    t["motion_N"] = t.NH-t.NN
    t["motion_H"] = t.HH-t.HN
    t["configuration_N"] = t.HN-t.NN
    t["configuration_H"] = t.HH-t.NH
    t["motion"] = (t.motion_N+t.motion_H)/2
    t["configuration"] = (t.configuration_N+t.configuration_H)/2
    t["interaction"] = t.motion_H-t.motion_N
    t["difference"] = t.configuration-t.motion
    t["gap"] = t.HH-t.NN
    check(t.motion+t.configuration,t.gap,1e-10)
    check(t.interaction,t.configuration_H-t.configuration_N,1e-10)
    check(t.difference,t.HN-t.NH,1e-10)
    return t


def classify(g,timing,panel,ready):
    hist = g.groupby("seed")[METRICS].median()
    if g.empty:
        return [],hist,"unresolved"
    values = g[METRICS].to_numpy()
    groups = [np.flatnonzero(g.seed==s) for s in hist.index]
    draws = np.random.default_rng(708000).integers(len(groups),size=(10000,len(groups)))
    estimates = np.array([np.median(values[np.concatenate([groups[k] for k in draw])],axis=0)
                          for draw in draws])
    bounds = np.percentile(estimates,[2.5,97.5],axis=0).T
    sides = g.groupby("side")[METRICS].median().reindex([1,-1])
    rows,results = [],{}
    for metric,(lo,hi) in zip(METRICS,bounds):
        val = g[metric].median()
        left,right = sides[metric]
        pos,neg = (hist[metric]>0).sum(),(hist[metric]<0).sum()
        sign = 0
        if ready and len(hist)>=12 and g.side.nunique()==2:
            if val>=.05 and left>0 and right>0 and pos>=.75*len(hist):
                sign = 1
            if val<=-.05 and left<0 and right<0 and neg>=.75*len(hist):
                sign = -1
        results[metric] = sign
        rows.append([timing,panel,metric,len(g),val,left,right,len(hist),pos,neg,lo,hi,sign])
    larger = "unresolved"
    for metric,sign in [("configuration",1),("motion",-1)]:
        if results[metric]==1 and results["difference"]==sign:
            larger = metric
    return rows,hist,larger


def analyze(data):
    ref = pd.read_csv("docs/phase2-a107-turns.csv").set_index(["seed","epoch"])
    rows,forces,shams = [],[],[]
    with np.load("docs/phase2-a107-body.npz") as archive:
        for seed in SEEDS:
            a,b,c = verify_seed(seed,data[seed],ref,archive)
            rows.extend(a)
            forces.extend(b)
            shams.extend(c)
    assert len(shams)==135 and len(rows)==258 and len(forces)==516
    t = effects(pd.DataFrame(rows))
    f = pd.DataFrame(forces,columns="seed epoch side timing recipient sham_impulse sham_peak impulse peak impulse_limit peak_limit flagged".split())
    shams = pd.DataFrame(shams)
    stats,history,gates = [],[],[]
    for timing in TIMES:
        g = t[t.timing==timing]
        assert len(g)==129
        minimum = g[["NN_up","NH_up","HN_up","HH_up"]].min().min()
        ready = minimum>=.8 and g.clean.mean()>=.9
        verdict = []
        for panel,subset in [("all",g),("clean",g[g.clean])]:
            entries,hist,larger = classify(subset,timing,panel,ready)
            stats.extend(entries)
            history.append(hist.reset_index().assign(timing=timing,panel=panel))
            verdict.append(larger)
        gates.append([timing,minimum,g.clean.sum(),len(g),ready,*verdict,
                      verdict[0] if verdict[0]==verdict[1] else "unresolved"])
    gates = pd.DataFrame(gates,columns="timing min_up clean total eligible all_pairs clean_pairs larger".split())
    stats = pd.DataFrame(stats,columns="timing panel metric pairs median left right histories positive negative low high direction".split())
    return dict(turns=t,forces=f,shams=shams,stats=stats,histories=pd.concat(history,ignore_index=True),
                gates=gates,impacts=f.groupby(["timing","recipient"]).agg(
                    flagged=("flagged","sum"),n=("seed","size"),max_peak=("peak","max"),
                    max_impulse=("impulse","max"),median_peak=("peak","median"),
                    median_impulse=("impulse","median")).reset_index())


if __name__=="__main__":
    data = {}
    for seed in SEEDS:
        with np.load(path(108,seed,"motion")) as f:
            data[seed] = dict(f)
    frames = analyze(data)
    np.savez_compressed(BASE+"body.npz",**{f"{s}_{k}":v for s in SEEDS for k,v in data[s].items()})
    for key,d in frames.items():
        d.to_csv(BASE+key+".csv",index=False)
        if key in ("gates","impacts"):
            print(d.to_string(index=False))
    print(frames["stats"].query("metric in ['configuration','motion','difference','interaction']").to_string(index=False))
