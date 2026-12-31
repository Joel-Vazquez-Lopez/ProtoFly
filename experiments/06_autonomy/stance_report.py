"""A59 body replay and preregistered balance and movement criteria."""
import numpy as np
import pandas as pd
from stance import MODES,SEEDS,path,BASE,trace
from noisy import BASE as REF,schedule
from coordination_report import motion


def load():
    data = {}
    for seed in SEEDS:
        for mode in MODES:
            with np.load(path(seed,mode)) as f:
                for k,v in f.items():
                    data[f"{seed}_{mode}_{k}"] = v
    return data


def measure(data,seed,mode,commands=None,plan=None):
    a,up,c = [data[f"{seed}_{mode}_{k}"] for k in ("poses","up","control")]
    assert a.shape==(241,7) and up.shape==(12000,) and c.shape==(240,6)
    assert np.isfinite(up).all() and np.isfinite(c).all()
    np.testing.assert_allclose(up[49::50],a[1:,6],atol=1e-10)
    d = trace(seed,"a56") if commands is None else commands
    w = d.walking.to_numpy()[1:]
    np.testing.assert_allclose(a[:,1],d.turn,atol=1e-9,rtol=0)
    np.testing.assert_array_equal(w,c[:,3])
    start = w & ~np.r_[False,w[:-1]]
    stop = ~w & np.r_[False,w[:-1]]
    ramp = mode=="ramp"
    np.testing.assert_array_equal(c[:,4],start&ramp)
    np.testing.assert_array_equal(c[:,5],stop&ramp)
    expected = .05*np.cumsum(w)+.005*(ramp&~w&(np.cumsum(w)>0))
    np.testing.assert_allclose(c[:,0],expected,atol=1e-9,rtol=0)
    applied = 0.
    for i,walking in enumerate(w):
        if walking:
            applied = a[i+1,1]
        assert abs(applied-c[i,1])<1e-9
    assert (c[~w&~(stop&ramp),2]==0).all()
    dy,v,l = motion(a)
    plan = schedule(seed) if plan is None else plan
    first,end,offset = plan[0][0],plan[-3][1],plan[-1][1]
    epochs = []
    signs = []
    for j,(i,k,side,h,low) in enumerate(plan[:-2]):
        yaw = side*dy[i:k].sum()
        signs.append(yaw>0)
        epochs.append([seed,mode,j,i,k,side,yaw,yaw>0,yaw>=.05,w[i:k].sum()])
    pre = v[first-20:first].mean()
    speed = v[first:end].mean()
    final = v[-20:].mean()
    drift = l[offset-10:offset].sum()
    air = l[first-20:first].sum()
    upright = min(up.min(),a[0,6])>=.8
    advance = pre>0 and speed>=max(1.,.5*pre)
    pause = drift<=.1*air
    recovery = pre>0 and final>=.5*pre
    timely = w[first-20:first].sum()>=12 and not w[offset-10:offset].any() and w[offset:offset+20].any()
    passed = all(signs) and upright and advance and pause and recovery
    return [seed,mode,signs[0],np.mean(signs[1:]),sum(signs[1:4]),sum(signs[-3:]),up.min(),a[:,6].min(),
            c[:,2].max(),pre,speed,final,air,drift,upright,advance,pause,recovery,timely,passed],epochs


def audit(data,modes=MODES,commands=None):
    h = pd.read_csv(REF+"histories.csv")
    base = h[h.rule=="a56"].set_index("seed")
    old = h[h.rule=="a55"].speed.median()
    ref = pd.read_csv(REF+"epochs.csv")
    ref = ref[(ref.rule=="a56")&(ref.kind!="weak")].set_index(["seed","epoch"])
    results = [measure(data,s,m,None if commands is None else commands(s,m)) for s in SEEDS for m in modes]
    d = pd.DataFrame([a for a,_ in results],columns=("seed mode initial mean_reversal early late min_ms min_50ms max_jump "
        "pre_speed speed final_speed air_path drift upright advance pause recovery timely full").split())
    e = pd.DataFrame([r for _,rows in results for r in rows],columns="seed mode epoch start end side signed_yaw correct robust walking".split())
    e["baseline"] = [ref.loc[s,j].correct for s,j in zip(e.seed,e.epoch)]
    gates = []
    for mode in modes:
        s = d[d["mode"]==mode].set_index("seed")
        r = e[(e["mode"]==mode)&(e.epoch>0)]
        assert len(r)==135
        if commands is None:
            np.testing.assert_array_equal(s.timely,base.timely)
        shared = [("left",r[r.side==1].correct.mean(),.80),("right",r[r.side==-1].correct.mean(),.80),
                  ("initial",s.initial.sum(),15),("upright",s.upright.sum(),16),("pause",s.pause.sum(),15),
                  ("recovery",s.recovery.sum(),15)]
        mechanical = shared+[("advance",s.advance.sum(),15),("correct",r.correct.sum(),110),
                            ("late",s.late.sum(),36),("speed_vs_a56",s.speed.median()/base.speed.median(),.90)]
        # Recompute the historical validation using its original 50 ms sampling.
        up50 = s.min_50ms>=.8
        full50 = up50&s.advance&s.pause&s.recovery&s.initial&(s.mean_reversal==1)
        validation = [(k,up50.sum() if k=="upright" else v,n) for k,v,n in shared]+[
            ("pooled",r.correct.mean(),.875),("mean",s.mean_reversal.mean(),.85),("timely",s.timely.sum(),15),
            ("full",full50.sum(),12),("speed_vs_a55",s.speed.median()/old,.9)]
        for panel,criteria in [("A59",mechanical),("A57",validation)]:
            gates.extend([mode,panel,k,v,n,v>=n] for k,v,n in criteria)
    return d,e,pd.DataFrame(gates,columns="mode panel criterion observed required passed".split())


if __name__=="__main__":
    data = load()
    d,e,g = audit(data)
    for name,frame in zip(["histories","epochs","gates"],[d,e,g]):
        frame.to_csv(BASE+name+".csv",index=False)
    np.savez_compressed(BASE+"body.npz",**data)
    print(g.round(4).to_string(index=False))
    print(d.groupby("mode")[["early","late","full"]].sum())
    print(d.groupby("mode")[["min_ms","min_50ms","max_jump","speed"]].agg(["min","median","max"]).to_string())
    print(d[d.seed==657014].round(4).to_string(index=False))
    r = e[e.epoch>0]
    print(r.groupby(["mode","baseline","correct"]).size())
