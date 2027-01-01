"""Reconstruct the scalar passed to the gait, including the restart ramp."""
import numpy as np
import pandas as pd
from burst import commands, schedule, SEEDS
from handover import smooth

BASE = "docs/phase2-a103-"
STATES = ("walk","restart","stop")


def check(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=1e-8)


def reconstruct(d,c,p,ramps):
    u = applied = 0.
    started = prev = False
    rows,trace = [],[]
    for k,r in enumerate(d.itertuples()):
        if r.clear_turn:
            u = 0.
        origin = applied
        restart = r.walking and started and not prev
        duration = 500 if restart and abs(u-origin)>.4 and abs(u)>.6 else 100
        filtered = sent = 0.
        for j in range(500):
            u += (r.target-u)*.0001/.1
            if r.walking:
                applied = origin+(u-origin)*smooth((j+1)/duration) if j<duration else u
                filtered += u*.1
                sent += applied*.1
                if restart:
                    trace.append((u,applied))
        state = "restart" if restart else "walk" if r.walking else "stop"
        rows.append((state,duration/10 if r.walking else 0,u,applied,filtered,sent))
        prev = r.walking
        started |= prev
    a = pd.DataFrame(rows,columns="state ramp_ms endpoint applied filtered sent".split())
    np.testing.assert_array_equal(d.walking,c[:,3])
    check(a.endpoint,p[1:,1])
    check(a.applied,c[:,1])
    check(np.asarray(trace).reshape(-1,2),ramps.reshape(-1,8)[:,:2])
    a["yaw"] = np.diff(np.unwrap(p[:,5]))
    return a


def analyze():
    prior = pd.read_csv("docs/phase2-a102-turns.csv").set_index(["seed","epoch"])
    ref = pd.read_csv("docs/phase2-a100-turns.csv").set_index(["seed","epoch"])
    windows,turns = [],[]
    with np.load("docs/phase2-a100-body.npz") as f, np.load("docs/phase2-a81-memory.npz") as old:
        for seed in SEEDS:
            a = reconstruct(commands(seed,"memory").iloc[1:],f[f"{seed}_control"],
                            f[f"{seed}_poses"],old[f"{seed}_memory_ramps"])
            for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
                g = a.iloc[i:z].copy()
                keys = ["endpoint","applied","filtered","sent","yaw"]
                g[keys] *= side
                g["ms"] = (g.index-i)*50
                moving = g.state!="stop"
                net = g.loc[moving,"endpoint"].sum()
                check(net,prior.loc[(seed,j),"net"])
                check(g.yaw.sum(),ref.loc[(seed,j),"yaw"])
                good = g.sent>=5
                row = dict(seed=seed,epoch=j,side=side,correct=g.yaw.sum()>0,net=net,
                           walking_ms=50*moving.sum(),first_ms=g.loc[good,"ms"].min())
                windows.append(g.assign(**{k:row[k] for k in ("seed","epoch","side","correct")}))
                for key in ["filtered","sent","yaw"]:
                    row[key] = g[key].sum()
                    for state in STATES:
                        row[state+"_"+key] = g.loc[g.state==state,key].sum()
                    check(sum(row[s+"_"+key] for s in STATES),row[key])
                    row["early_"+key] = g[key].iloc[:2].sum()
                    row["later_"+key] = g[key].iloc[2:].sum()
                    check(row["early_"+key]+row["later_"+key],row[key])
                turns.append(row)
    t = pd.DataFrame(turns)
    assert len(t)==135 and t.correct.sum()==115
    moving_yaw = t.walk_yaw+t.restart_yaw
    tests = dict(split=np.where(t.side==1,t.sent>0,t.sent<=0),
                 ramp=(t.filtered>0)&(t.sent<=0),stop=(moving_yaw>0)&~t.correct,
                 restart=(t.walk_yaw>0)&(moving_yaw<=0),opposed=(t.sent>0)&(moving_yaw<=0))
    gates = []
    for key,mask in tests.items():
        t[key] = mask
        for side in [1,-1]:
            misses = t[(t.side==side)&~t.correct]
            hit = misses[misses[key]]
            limit = (8 if side==1 else 5) if key=="split" else len(misses)//2
            gates.append([key,side,len(hit),len(misses),hit.seed.nunique(),limit,
                          len(hit)>=limit and hit.seed.nunique()>=4])
    summary = t.groupby(["side","correct"]).agg(
        n=("seed","size"),positive=("sent",lambda x:(x>0).sum()),
        no_walk=("walking_ms",lambda x:(x==0).sum()),never=("first_ms",lambda x:x.isna().sum()),
        **{k:(k,"median") for k in ["first_ms","filtered","sent","early_sent","later_sent",
            "early_yaw","later_yaw","walk_yaw","restart_yaw","stop_yaw","yaw"]}).reset_index()
    return dict(windows=pd.concat(windows,ignore_index=True),turns=t,summary=summary,
                gates=pd.DataFrame(gates,columns="test side hits misses histories minimum passed".split()))


if __name__=="__main__":
    for key,d in analyze().items():
        d.to_csv(BASE+key+".csv",index=False)
        if key in ("summary","gates"):
            print(d.to_string(index=False))
