"""A112. Compare fixed and contact-based pulses in the same physical time bins."""
import numpy as np
import pandas as pd
from contact_release import BASE, path, SEEDS
from front_placement import PATTERNS
from front_placement_report import reference, verify, compare, check, ACTIVE
from noisy import schedule


def first_contact(trace,leg,age):
    ix = np.flatnonzero((age>=40)&(age<100)&(trace[:,leg]>0))
    return int(ix[0]) if ix.size else None


def reconstruct(trace,leg,walk,order,log):
    # Reconstruct trigger and taper from contact and walking records only.
    end = np.cumsum(walk)-50*order
    age = end-walk.astype(int)
    hit = first_contact(trace,leg,age)
    limit = np.flatnonzero(end>=100)
    trigger = hit if hit is not None else (int(limit[0]) if len(limit) else None)
    reason = 1 if hit is not None else (2 if trigger is not None else 0)
    when = end[trigger] if trigger is not None else 100
    latched = np.arange(len(walk)) >= (trigger if trigger is not None else len(walk))
    np.testing.assert_array_equal(log[:,1],np.where(latched,when,-1))
    np.testing.assert_array_equal(log[:,2],np.where(latched,reason,0))
    fraction = np.clip(np.minimum((end-20)/10,(when+10-end)/10),0.,1.)
    check(log[:,0],3*fraction**2-2*fraction**3,1e-10)
    if trigger is not None:
        check(log[trigger,0],1.)
    return age,hit,reason,when if reason else np.nan,bool(reason and end[-1]>=when+10)


def compare_feet(seed,h,f,old):
    rows = []
    for j,(i,z,*_) in enumerate(schedule(seed)[1:-2],1):
        orig = f"{seed}_{i}_"
        for k in ("state","plans","sham_poses","sham_control","sham_sent","sham_up","sham_trace"):
            check(f[f"{i}_{k}"],old[orig+k])
        c = f[f"{i}_sham_control"]
        active = np.flatnonzero(c[:,3])
        if len(active)<2:
            continue
        walk = np.repeat(c[active[0]+1:,3].astype(bool),50)
        ticks = np.flatnonzero(walk)
        baseline = f[f"{i}_sham_trace"]
        for arm in ACTIVE:
            key = f"{i}_{arm}_"
            trace = f[key+"trace"]
            fixed = old[orig+arm+"_trace"]
            log = f[key+"feedback"]
            plans = f[f"{i}_plans"]
            assert log.shape==(len(walk),len(plans),3)
            for order,plan in enumerate(plans):
                leg = int(plan[0])
                col,sign = 6+leg//3,PATTERNS[arm][leg//3]
                age,hit,reason,when,complete = reconstruct(trace,leg,walk,order,log[:,order])
                fixed_hit = first_contact(fixed,leg,age)
                def delta(t):
                    return sign*(t[:,col]-baseline[:,col])
                ix = ticks[50*order+45:50*order+50]
                shift = delta(trace)[hit] if hit is not None else np.nan
                prior = delta(fixed)[fixed_hit] if fixed_hit is not None else np.nan
                rows.append(dict(seed=seed,epoch=j,history=h,arm=arm,leg="LF" if leg==0 else "RF",
                    order=order,sign=sign,swing=delta(trace)[ix].mean(),contact=shift,
                    fixed_contact=prior,gain=shift-prior,first_ms=hit,fixed_ms=fixed_hit,
                    contact_age=age[hit] if hit is not None else np.nan,
                    fixed_age=age[fixed_hit] if fixed_hit is not None else np.nan,
                    paused=hit is not None and not walk[hit],reason=["truncated","contact","timeout"][reason],
                    release_age=when,taper_complete=complete))
    return rows


def analyze(data):
    prior = reference()
    rows,feet,checks = [],[],[]
    for h in "NH":
        with np.load(f"docs/phase2-a110-{h}.npz") as archive,np.load(f"docs/phase2-a111-{h}.npz") as old:
            for seed in SEEDS:
                f = data[h,seed]
                a,_,c = verify(seed,h,f,archive,prior)
                rows.extend(a)
                checks.extend(c)
                feet.extend(compare_feet(seed,h,f,old))
    assert len(rows)==len(checks)==129*2*5 and len(feet)==2008
    t = pd.DataFrame(rows,columns="seed epoch side phase history arm walking_ms yaw late min_up jump distance support moment lateral".split())
    feet = pd.DataFrame(feet)
    validation = pd.DataFrame(checks,columns="seed epoch history arm error gross nonleg force_error relative".split())
    assert t[t.arm=="sham"].min_up.min()>=.8
    frames = compare(t,feet,seed=712000)
    groups = feet.groupby(["arm","history","leg"])
    timing = groups.agg(fixed_contact=("fixed_contact","median"),gain=("gain","median"),
        common=("gain","count"),fixed_n=("fixed_contact","count"),contact_age=("contact_age","median"),
        paused=("paused","sum"),timeouts=("reason",lambda x:(x=="timeout").sum()),
        truncated=("reason",lambda x:(x=="truncated").sum()),completed=("taper_complete","sum"))
    d = frames["delivery"].join(timing,on=["arm","history","leg"])
    d["passed"] &= d.contact>=.005
    frames["delivery"] = d
    keys = ["arm","seed","epoch"]
    fixed = pd.read_csv("docs/phase2-a111-pairs.csv").set_index(keys)
    p = frames["pairs"].join(fixed[["yaw"]].rename(columns={"yaw":"fixed"}),on=keys,validate="one_to_one")
    assert p.fixed.notna().all()
    p["vs_fixed"] = p.yaw-p.fixed
    frames["pairs"] = p
    gates = frames["gates"]
    gates["placement"] = gates.arm.map(d.groupby("arm").passed.all())
    gates["left_gain"] = gates.arm.map(d[d.leg=="LF"].groupby("arm").gain.min())>0
    gates["vs_fixed"] = gates.arm.map(p.groupby("arm").vs_fixed.median())
    gates["benefit"] = gates.placement & gates.left_gain & gates.safe & gates.drift & (gates.vs_fixed>0)
    gates["mechanism"] = gates.benefit & gates.torque
    return dict(turns=t,feet=feet,validation=validation,**frames)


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
                with np.load(path(112,seed,h)) as f:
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
