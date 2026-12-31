"""A75 fixed gates, paired outcomes and bootstrap by history."""
import sys
import numpy as np
import pandas as pd
from independent import verify as check_input, schedule
from handover_report import load, verify
from holdout import BASE, SEEDS, commands, chosen
from stance_report import measure


def audit(data, seeds=SEEDS):
    candidate = chosen()
    modes = ["original",candidate]
    histories,epochs,events,windows = [],[],[],[]
    for seed in seeds:
        check_input(seed)
        for mode in modes:
            k = f"{seed}_{mode}_"
            cmd = commands(seed,mode)
            a,b = measure(data,seed,mode,cmd,schedule(seed))
            loss = np.flatnonzero(data[k+"up"]<.8)
            histories.append(a+[a[14] and a[16],loss[0]+1 if len(loss) else -1])
            epochs.extend(b)
            events.extend(verify(data,seed,mode))
            windows.append(cmd.assign(seed=seed,mode=mode))
        np.testing.assert_array_equal(data[f"{seed}_original_poses"][:,1],data[f"{seed}_{candidate}_poses"][:,1])
    h = pd.DataFrame(histories,columns=("seed mode initial mean_reversal early late min_ms min_50ms max_jump "
        "pre_speed speed final_speed air_path drift upright advance pause recovery timely full upright_pause loss_ms").split())
    e = pd.DataFrame(epochs,columns="seed mode epoch start end side signed_yaw correct robust walking".split())
    r = pd.DataFrame(events,columns="seed mode start gait origin turn duration up minimum max_step".split())
    ref = h.query('mode=="original"').speed.median()
    rev = e[e.epoch>0]
    paired = rev.pivot(index=["seed","epoch"],columns="mode",values="correct").rename_axis(columns=None).reset_index()
    assert not paired.isna().any().any()
    paired["delta"] = paired[candidate].astype(int)-paired.original.astype(int)
    byseed = paired.groupby("seed").delta.mean().to_numpy()
    dist = np.random.default_rng(675000).choice(byseed,size=(10000,len(byseed))).mean(axis=1)
    summary = pd.DataFrame([dict(histories=len(seeds),total=len(paired),gain=(paired.delta>0).sum(),
                                 loss=(paired.delta<0).sum(),mean=byseed.mean(),
                                 lower=np.quantile(dist,.025),upper=np.quantile(dist,.975))])
    gates = []
    if len(seeds)==16:
        for mode in modes:
            s = h[h["mode"]==mode]
            x = rev[rev["mode"]==mode]
            shared = [(key,s[key].sum(),15) for key in ["upright_pause","recovery","advance","initial"]]
            shared += [("upright",s.upright.sum(),16),("left",x[x.side==1].correct.mean(),.80),
                       ("right",x[x.side==-1].correct.mean(),.80),("late",s.late.sum(),36),
                       ("speed",s.speed.median()/ref,.9)]
            primary = shared+[("pooled",x.correct.mean(),.875),("mean",s.mean_reversal.mean(),.85),
                              ("timely",s.timely.sum(),15),("full",s.full.sum(),12),
                              ("steering",x.correct.sum(),paired.original.sum())]
            for panel,criteria in [("mechanical",shared+[("pooled",x.correct.mean(),110/135)]),("primary",primary)]:
                gates.extend([mode,panel,k,v,t,v>=t] for k,v,t in criteria)
    return dict(histories=h,epochs=e,restarts=r,windows=pd.concat(windows,ignore_index=True),
                paired=paired,summary=summary,gates=pd.DataFrame(gates,columns="mode panel criterion observed required passed".split()))


def publish(seeds=SEEDS):
    modes = ["original",chosen()]
    data = load(75,modes,seeds)
    frames = audit(data,seeds)
    for mode in modes:
        np.savez_compressed(BASE+mode+".npz",**{k:v for k,v in data.items() if k.split("_")[1]==mode})
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv", index=False)
    print(frames["summary"].to_string(index=False))
    h,g=frames["histories"],frames["gates"]
    print(h.groupby("mode").speed.median())
    print(g[g.panel=="primary"].pivot(index="mode",columns="criterion",values="observed").round(4).to_string())
    print(h[~h.upright][["seed","mode","loss_ms","min_ms"]])


if __name__=="__main__":
    publish()
