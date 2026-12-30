"""A55 history-level comparisons. Schedule labels enter only for scoring."""
import numpy as np
import pandas as pd
from irregular import BASE,SEEDS,schedule,generate
from irregular_body import RULES,path,trace,signals
from bilateral_report import verify
from matched import SEEDS as PAIRINGS
from command_replay import replay


def load():
    return {f"{seed}_{rule}":pd.read_csv(path(seed,rule),float_precision="round_trip").to_numpy()
            for seed in SEEDS for rule in RULES}


def check_brain(seed,edges):
    plan = schedule(seed)
    with np.load(f"{BASE}{seed}.npz") as f:
        np.testing.assert_array_equal(plan,f["schedule"])
        assert f["scope"]==3395 and f["gain"]==.25 and f["pairing"]==PAIRINGS[(seed-655001)%2]
        t,_ = generate(seed,int(f["n"]),int(f["nl"]))
        np.testing.assert_array_equal(np.bincount(t//500,minlength=140),f["applied"])
        assert not f["applied"][plan[-1][1]:].any()
        verify(f,edges)
    return plan


def run(seed,plan,data):
    strong = plan[:-2]
    start,end,offset = strong[0][0],strong[-1][1],plan[-1][1]
    expected = {p[0] for p in strong}
    x,target,l,r = signals(seed)
    active = replay(x)
    stopped = not active[offset-10:offset].any()
    delay = next((k-offset+1 for k in range(offset,140) if active[k]),-1)
    timely = stopped and active[start-20:start].sum()>=12 and 1<=delay<=20
    rows,epochs,events = [],[],[]
    for rule in RULES:
        d = trace(seed,rule)
        np.testing.assert_array_equal(active,d.walking.iloc[1:])
        assert len(d)==141
        a = data[f"{seed}_{rule}"]
        assert a.shape==(141,7) and np.isfinite(a).all()
        np.testing.assert_allclose(a[:,0],np.arange(141)*.05,atol=1e-8,rtol=0)
        np.testing.assert_allclose(a[:,1],d.turn,atol=1e-8,rtol=0)
        triggers = set(np.flatnonzero(d.clear_turn.to_numpy()[1:]))
        if rule=="sensory":
            for k in sorted(expected|triggers):
                events.append([seed,k,k in expected,k in triggers,l[k],r[k]])
            prefix = min(triggers,default=140)+1
            np.testing.assert_allclose(a[:prefix],data[f"{seed}_original"][:prefix],atol=1e-7,rtol=0)
        yaw = np.unwrap(a[:,5])
        theta = (yaw[:-1]+yaw[1:])/2
        delta = np.diff(a[:,2:4],axis=0)
        progress = (delta*np.column_stack([np.cos(theta),np.sin(theta)])).sum(axis=1)/.05
        length = np.linalg.norm(delta,axis=1)
        pre = progress[start-20:start].mean()
        speed = progress[start:end].mean()
        final = progress[-20:].mean()
        air_path = length[start-20:start].sum()
        drift = length[offset-10:offset].sum()
        correct = []
        for j,(i,k,side,hi,lo) in enumerate(plan):
            kind = ("initial" if j==0 else "reversal") if j<len(strong) else "weak"
            angle = side*(yaw[k]-yaw[i])
            if kind!="weak":
                correct.append(angle>0)
            epochs.append([seed,rule,kind,i,k,side,hi,lo,angle,angle>0,angle>=.05,active[i:k].sum(),
                           side*target[i:k].sum(),progress[i:k].mean()])
        upright = a[:,6].min()>=.8
        advance = pre>0 and speed>=max(1.,.5*pre)
        pause = drift<=.1*air_path
        recovery = pre>0 and final>=.5*pre
        passed = upright and all(correct) and advance and pause and recovery
        rows.append([seed,rule,correct[0],np.mean(correct[1:]),all(correct[1:]),a[:,6].min(),pre,speed,final,
                     air_path,drift,upright,advance,pause,recovery,passed,stopped,delay,timely,
                     len(expected-triggers),len(triggers-expected)])
    return rows,epochs,events


def audit(data):
    edges = pd.read_csv("docs/phase2-a28-inputs.csv").set_index(["pre_root_id","post_root_id"])
    results = [run(seed,check_brain(seed,edges),data) for seed in SEEDS]
    columns = ["seed rule initial reversal_rate all_reversals min_up pre_speed strong_speed final_speed air_path pause_path upright advance pause recovery passed stopped first_bin timely missed extra",
               "seed rule kind start end side high low signed_yaw correct robust walking signed_target speed",
               "seed window expected triggered left right"]
    d,e,t = [pd.DataFrame(sum(items,[]),columns=c.split()) for items,c in zip(zip(*results),columns)]
    a,b = [d[d.rule==rule].set_index("seed") for rule in RULES]
    rev = e[(e.rule=="sensory")&(e.kind=="reversal")]
    gates = [("mean_reversal",b.reversal_rate.mean(),.85),("left",rev[rev.side==1].correct.mean(),.8),
             ("right",rev[rev.side==-1].correct.mean(),.8),("all_reversals",b.all_reversals.sum(),12),
             ("initial",b.initial.sum(),14),("paired_gain",(b.reversal_rate-a.reversal_rate).mean(),.05),
             ("exact_events",((b.missed+b.extra)==0).sum(),15),("upright",b.upright.sum(),16),
             ("pause",b.pause.sum(),15),("recovery",b.recovery.sum(),15),("full",b.passed.sum(),12),
             ("speed_ratio",b.strong_speed.median()/a.strong_speed.median(),.9)]
    g = pd.DataFrame(gates,columns=["criterion","observed","required"])
    g["passed"] = g.observed>=g.required
    return d,e,t,g


if __name__=="__main__":
    data = load()
    d,e,t,g = audit(data)
    for name,frame in zip(["histories","epochs","events","gates"],[d,e,t,g]):
        frame.to_csv(BASE+name+".csv",index=False)
    np.savez_compressed(BASE+"body.npz",**data)
    print(g.to_string(index=False))
    print(d.groupby("rule")[["initial","all_reversals","upright","advance","pause","recovery","passed","stopped","timely"]].sum().to_string())
    print(d.groupby("rule").agg(dict(reversal_rate="mean",strong_speed="median")))
    print(e.groupby(["rule","kind","side"]).agg(n=("seed","size"),correct=("correct","sum"),robust=("robust","sum")))
    print(d[d.rule=="sensory"].round(3).to_string(index=False))
