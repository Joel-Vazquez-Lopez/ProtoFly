"""A114 matched loading, drift, movement and steering checks."""
import numpy as np
import pandas as pd
from load_reflex import BASE, ARMS, SEEDS, path
from front_placement_report import check, reference, schedule

ACTIVE = ["yield","reverse"]


def verify(seed,h,f,old,prior,arms=ARMS,rebuild=None):
    assert all(np.isfinite(v).all() for v in f.values())
    rows,validation = [],[]
    for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
        sham = f"{i}_sham_"
        c = f[sham+"control"]
        active = np.flatnonzero(c[:,3])
        start = 0 if h=="S" else (active[0]+1 if len(active)>=2 else z-i)
        sent = f[sham+"sent"]
        assert len(sent)==len(active)*500
        if h=="S":
            for label,sl in [("poses",slice(i,z+1)),("control",slice(i,z)),("up",slice(i*50-1,z*50))]:
                check(f[sham+label],old[f"{seed}_memory_{label}"][sl])
        else:
            assert not sent[500:].any()
            for label in ["poses","control","up","sent"]:
                check(f[sham+label],old[f"{seed}_{i}_{label}"])
            if start==z-i:
                assert (seed,j) not in prior.index
                continue
            t = old[f"{seed}_{i}_trace"]
            check(f[sham+"trace"],np.column_stack([t[:,:,11],t[:,[0,3],13]*[1,-1],
                    t[:,[0,3],17].sum(1),t[:,:3,15]+t[:,3:,15]]))
        walk = np.repeat(c[start:,3].astype(bool),50)
        ticks = np.flatnonzero(walk)
        phase = round((c[0,0]-.05*c[0,3] if not start else c[start-1,0])/.05)%2
        if h!="S":
            ref = prior.loc[seed,j]
            assert ref.phase==phase and ref.side==side and len(ticks)==ref.walking_ms
        for arm,sign in arms.items():
            key = f"{i}_{arm}_"
            p,b,u,t,e = [f[key+k] for k in ("poses","control","up","trace","checks")]
            np.testing.assert_array_equal(b[:,[0,1,3]],c[:,[0,1,3]])
            np.testing.assert_array_equal(p[:start+1],f[sham+"poses"][:start+1])
            np.testing.assert_array_equal(u[:start*50+1],f[sham+"up"][:start*50+1])
            check(p[:,6],u[::50])
            assert t.shape==(len(walk),12) and t[:,:6].min()>=0 and t[:,:6].max()<=1
            assert e[1]>0 and e[0]/e[1]<=.01 and e[4]<=.000800001
            expected = np.zeros((len(t),2))
            valid = (walk[1:]&walk[:-1])[:,None] & (t[:-1,[0,3]]>0)
            expected[1:] = sign*np.clip(t[:-1,6:8]*.1,-.03,.03)*valid
            if rebuild is not None:
                expected = rebuild(t,walk,arm,seed,j,h)
            if sign:
                check(f[key+"request"],expected,1e-12)
            validation.append([seed,j,h,arm,e[0]/e[1],e[3],e[4],np.count_nonzero(expected),
                               (abs(expected)>=.03).sum(),len(sent)])
            p = p[start:]
            right = -np.diff(np.unwrap(p[:,5]))
            if not sign and h!="S":
                check(right.sum(),ref[h])
            delta = np.diff(p[:,2:4],axis=0)
            distance = np.linalg.norm(delta,axis=1).sum()
            forward = (delta[:,0]*np.cos(p[:-1,5])+delta[:,1]*np.sin(p[:-1,5])).sum()
            early = t[ticks[:100]]
            load = abs(early[:,6:8]).mean() if len(early) else np.nan
            moments = early[:,8:].mean(0) if len(early) else np.full(4,np.nan)
            later = right[ticks[99]//50+1:].sum() if len(ticks)>100 else np.nan
            rows.append([seed,j,side,phase,h,arm,len(ticks),right.sum(),later,u.min(),
                         b[start:,2].max(),distance,forward,t[:,:6].mean(),load,*moments])
    return rows,validation


def compare(t,active=ACTIVE,seed=714000,require_advantage=True):
    safety,steering,pairs,gates = [],[],{},[]
    def section(arm,h):
        return t[(t.arm==arm)&(t.history==h)].set_index(["seed","epoch"]).sort_index()
    n0,h0,s0 = [section("sham",h) for h in "NHS"]
    assert len(n0)==len(h0)==129 and len(s0)==135
    assert n0.index.equals(h0.index)
    for arm in active:
        n,b,s = [section(arm,h) for h in "NHS"]
        for h,g,base in zip("NHS",[n,b,s],[n0,h0,s0]):
            assert g.index.equals(base.index)
            low = g.min_up.min()
            loss = (base.min_up-g.min_up).median()
            jump,distance,support,forward = [g[k].median()/base[k].median()
                                           for k in ("jump","distance","support","forward")]
            safe = (base.forward.median()>0 and low>=.8 and loss<=.01 and jump<=1.25
                    and min(distance,support,forward)>=.95)
            safety.append([arm,h,low,loss,jump,distance,support,forward,safe])
        for side in [1,-1]:
            x = -side*s.yaw[s.side==side]
            y = -side*s0.yaw[s0.side==side]
            correct,ref = (x>0).sum(),(y>0).sum()
            loss = (y-x).median()
            passed = correct>=.75*len(x) and ref-correct<=.05*len(x) and loss<=.05
            steering.append([arm,side,len(x),ref,correct,((y>0)&(x<=0)).sum(),
                             ((y<=0)&(x>0)).sum(),loss,passed])
        p = b[["side","phase","walking_ms"]].copy()
        p["arm"] = arm
        for metric in ("yaw","later","lateral","front","middle","hind"):
            p[metric] = (h0[metric]-n0[metric])-(b[metric]-n[metric])
        for h,g,base in [("N",n,n0),("H",b,h0)]:
            p[h+"_load"] = base.load-g.load
            p[h+"_yaw"] = base.yaw-g.yaw
        pairs[arm] = p
    safety = pd.DataFrame(safety,columns="arm history min_up loss jump path support forward passed".split())
    steering = pd.DataFrame(steering,columns="arm side turns sham correct lost gained loss passed".split())
    draws = np.random.default_rng(seed).integers(16,size=(10000,16))
    groups = [np.flatnonzero(n0.index.get_level_values("seed")==s) for s in SEEDS]
    x = np.column_stack([pairs[a].yaw for a in active])
    samples = [np.median(x[np.concatenate([groups[k] for k in draw])],axis=0) for draw in draws]
    for arm,other,(lo,hi) in zip(active,active[::-1],np.percentile(samples,[1.25,98.75],axis=0).T):
        g = pairs[arm]
        n,b = [section(arm,h) for h in "NH"]
        left,right = [g[g.side==side].yaw.median() for side in [1,-1]]
        p0,p1 = [g[g.phase==phase].yaw.median() for phase in [0,1]]
        positives = (g.groupby(level="seed").yaw.median()>0).sum()
        torque_pos = (g.groupby(level="seed").lateral.median()>0).sum()
        advantage = (g.yaw-pairs[other].yaw).median()
        torque_adv = (g.lateral-pairs[other].lateral).median()
        drift = (g.yaw.median()>=.05 and min(left,right,p0,p1,lo)>0
                 and (not require_advantage or min(advantage,torque_adv)>0) and positives>=12
                 and g.H_yaw.median()>=.05 and b.yaw.abs().median()<h0.yaw.abs().median()
                 and n.yaw.abs().median()<=n0.yaw.abs().median()+.02)
        load = (min(g.N_load.median(),g.H_load.median(),g.lateral.median())>=.01
                and torque_pos>=12 and g.front.median()>0)
        safe = safety[safety.arm==arm].passed.all()
        steer = steering[steering.arm==arm].passed.all()
        gates.append(dict(arm=arm,reduction=g.yaw.median(),low=lo,high=hi,left=left,right=right,
                          phase0=p0,phase1=p1,positive=positives,H_yaw=g.H_yaw.median(),N_yaw=g.N_yaw.median(),
                          abs_H=b.yaw.abs().median(),abs_N=n.yaw.abs().median(),N_load=g.N_load.median(),
                          H_load=g.H_load.median(),lateral=g.lateral.median(),positive_lateral=torque_pos,
                          front=g.front.median(),middle=g.middle.median(),hind=g.hind.median(),
                          later_n=g.later.count(),later=g.later.median(),advantage=advantage,torque_adv=torque_adv,
                          load=load,drift=drift,safe=safe,steer=steer,passed=load and drift and safe and steer))
    return dict(pairs=pd.concat(pairs.values()).reset_index(),safety=safety,steering=steering,gates=pd.DataFrame(gates))


def analyze(archived,exp=114,base=BASE,verify_replay=verify,score=compare):
    rows,validation = [],[]
    prior = reference()
    for h in "NHS":
        name = "81-memory" if h=="S" else "110-"+h
        data = {s:{} for s in SEEDS}
        if archived:
            with np.load(base+h+".npz") as f:
                for key in f.files:
                    s,k = key.split("_",1)
                    data[int(s)][k] = f[key]
        with np.load(f"docs/phase2-a{name}.npz") as old:
            for s in SEEDS:
                if not archived:
                    with np.load(path(exp,s,h)) as f:
                        data[s] = dict(f)
                a,b = verify_replay(s,h,data[s],old,prior)
                rows.extend(a)
                validation.extend(b)
        if not archived:
            np.savez_compressed(base+h+".npz",**{f"{s}_{k}":v for s in SEEDS for k,v in data[s].items()})
    turns = pd.DataFrame(rows,columns=("seed epoch side phase history arm walking_ms yaw later min_up jump "
                                      "distance forward support load lateral front middle hind").split())
    checks = pd.DataFrame(validation,columns=("seed epoch history arm wrench_error force_error max_step "
                                              "requests saturated steering_ticks").split())
    return dict(turns=turns,validation=checks,**score(turns))


if __name__=="__main__":
    for key,d in analyze(False).items():
        d.to_csv(BASE+key+".csv",index=False)
        if len(d)<10:
            print(d.round(6).to_string(index=False))
