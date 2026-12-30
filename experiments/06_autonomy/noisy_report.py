"""A57. Paired body outcomes scored against nominal directions, retaining every trial."""
import numpy as np
import pandas as pd
from noisy import BASE,SEEDS,WINDOWS,schedule,rates,generate
from noisy_body import RULES,path,trace
from coordination_report import motion
from bilateral_report import verify
from matched import SEEDS as PAIRINGS


def load():
    return {f"{s}_{r}":pd.read_csv(path(s,r),float_precision="round_trip").to_numpy()
            for s in SEEDS for r in RULES}


def check_brain(seed,edges):
    plan = schedule(seed)
    with np.load(f"{BASE}{seed}.npz") as f:
        assert f["scope"]==3395 and f["gain"]==.25 and f["pairing"]==PAIRINGS[(seed-657001)%2]
        np.testing.assert_array_equal(f["schedule"],plan)
        np.testing.assert_array_equal(f["hz"],rates(seed))
        ticks,_ = generate(seed,int(f["n"]),int(f["nl"]))
        np.testing.assert_array_equal(np.bincount(ticks//500,minlength=WINDOWS),f["applied"])
        assert not f["applied"][plan[-1][1]:].any()
        assert f["weights"].shape==(WINDOWS,4)
        verify(f,edges,WINDOWS)
    return plan


def run(seed,plan,data):
    start,end,offset = plan[0][0],plan[-3][1],plan[-1][1]
    expected = {p[0] for p in plan[:-2]}
    rows,epochs = [],[]
    for rule in RULES:
        d = trace(seed,rule)
        w = d.walking.to_numpy()[1:]
        target = d.target.to_numpy()[1:]
        a = data[f"{seed}_{rule}"]
        assert len(w)==WINDOWS and a.shape==(WINDOWS+1,7)
        dy,v,dist = motion(a)
        np.testing.assert_allclose(a[:,1],d.turn,atol=1e-9,rtol=0)
        if rule=="a55":
            baseline = w
            triggers = set(np.flatnonzero(d.clear_turn.to_numpy()[1:]))
        else:
            assert triggers==set(np.flatnonzero(d.clear_turn.to_numpy()[1:]))
            np.testing.assert_array_equal(a[:,1],data[f"{seed}_a55"][:,1])
            changes = np.flatnonzero(w!=baseline)
            prefix = changes[0]+1 if len(changes) else len(a)
            np.testing.assert_allclose(a[:prefix],data[f"{seed}_a55"][:prefix],atol=1e-7,rtol=0)
        correct = []
        for j,(i,k,side,h,l) in enumerate(plan):
            kind = "initial" if j==0 else "reversal" if j<len(plan)-2 else "weak"
            yaw = side*dy[i:k].sum()
            if kind!="weak":
                correct.append(yaw>0)
            epochs.append([seed,rule,j,kind,i,k,side,h,l,yaw,yaw>0,yaw>=.05,w[i:k].sum(),
                           side*target[i:k].sum(),v[i:k].mean()])
        pre = v[start-20:start].mean()
        speed = v[start:end].mean()
        final = v[-20:].mean()
        drift = dist[offset-10:offset].sum()
        air = dist[start-20:start].sum()
        upright = a[:,6].min()>=.8
        advance = pre>0 and speed>=max(1.,.5*pre)
        pause = drift<=.1*air
        recovery = pre>0 and final>=.5*pre
        stopped = not w[offset-10:offset].any()
        delay = next((k-offset+1 for k in range(offset,WINDOWS) if w[k]),-1)
        timely = stopped and 1<=delay<=20 and w[start-20:start].sum()>=12
        full = all(correct) and upright and advance and pause and recovery
        rows.append([seed,rule,correct[0],np.mean(correct[1:]),np.mean(correct[1:4]),np.mean(correct[-3:]),
                     all(correct[1:]),a[:,6].min(),pre,speed,final,air,drift,upright,advance,pause,recovery,
                     stopped,delay,timely,full])
    hz = rates(seed)
    windows = [[seed,k,*hz[k],k in expected,k in triggers] for k in range(WINDOWS)]
    return rows,epochs,windows


def audit(data):
    edges = pd.read_csv("docs/phase2-a28-inputs.csv").set_index(["pre_root_id","post_root_id"])
    results = [run(s,check_brain(s,edges),data) for s in SEEDS]
    columns = ["seed rule initial mean_reversal early late all_reversals min_up pre_speed speed final_speed air_path drift upright advance pause recovery stopped delay timely full",
               "seed rule epoch kind start end side high low signed_yaw correct robust walking signed_target speed",
               "seed window left_hz right_hz expected reset"]
    d,e,t = [pd.DataFrame(sum(items,[]),columns=c.split()) for items,c in zip(zip(*results),columns)]
    a,b = [d[d.rule==rule].set_index("seed") for rule in RULES]
    r = e[(e.kind=="reversal")&(e.rule=="a56")]
    gates = [("pooled",r.correct.mean(),.875),("left",r[r.side==1].correct.mean(),.8),
             ("right",r[r.side==-1].correct.mean(),.8),("mean",b.mean_reversal.mean(),.85),
             ("initial",b.initial.sum(),15),("upright",b.upright.sum(),16),("pause",b.pause.sum(),15),
             ("recovery",b.recovery.sum(),15),("timely",b.timely.sum(),15),
             ("full",b.full.sum(),12),("speed_ratio",b.speed.median()/a.speed.median(),.9)]
    g = pd.DataFrame(gates,columns="criterion observed required".split())
    g["passed"] = g.observed>=g.required
    return d,e,t,g


if __name__=="__main__":
    data = load()
    d,e,t,g = audit(data)
    for name,frame in zip(["histories","epochs","windows","gates"],[d,e,t,g]):
        frame.to_csv(BASE+name+".csv",index=False)
    np.savez_compressed(BASE+"body.npz",**data)
    print(g.to_string(index=False))
    print(d.groupby("rule")[["initial","all_reversals","upright","advance","pause","recovery","stopped","timely","full"]].sum().to_string())
    print(d.groupby("rule").agg(dict(mean_reversal="mean",early="mean",late="mean",speed="median")))
    print(e.groupby(["rule","kind","side"]).agg(n=("seed","size"),correct=("correct","sum"),robust=("robust","sum")))
    print(e[e.kind=="reversal"].pivot(index=["seed","epoch"],columns="rule",values="correct").value_counts())
    print(t.groupby(["expected","reset"]).size())
