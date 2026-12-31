"""Audit grip and applied steering transitions for A68 and later matched replays."""
import sys
import numpy as np
import pandas as pd
from handover import SEEDS, MODES, groups, path
from support_report import measure as horizontal
from stance_report import audit as score


def load(exp, modes, seeds=SEEDS):
    data = {}
    for mode in modes:
        for seed in seeds:
            with np.load(path(exp, seed, mode)) as f:
                data.update({f"{seed}_{mode}_{k}": v for k, v in f.items()})
    return data


def verify(data, seed, mode):
    k = f"{seed}_{mode}_"
    horizontal({key.replace(k, f"{seed}_original_"): v for key, v in data.items()
                if key.startswith(k)}, seed, "original", gradual_grip=mode=="grip")
    c, sensor, ramps, starts = (data[k+key] for key in ("control", "sensor", "ramps", "restarts"))
    up = np.r_[data[k+"poses"][0,6], data[k+"up"]]
    walk = c[:,3].astype(bool)
    expected = np.flatnonzero(walk & ~np.r_[False, walk[:-1]])[1:]
    np.testing.assert_array_equal(starts[:,0], expected*50)
    rows = []
    # Rebuild the unmodified adhesion schedule from elapsed walking ticks.
    walk_ms = np.repeat(walk, 50)
    tau = np.cumsum(np.repeat(walk_ms, 10)*.0001)[9::10]
    phase = (2*np.pi*10*tau[:,None]+np.pi*np.array([0,1,0,1,0,1]))%(2*np.pi)/(2*np.pi)
    nominal = np.vstack([np.zeros(6), ((phase<.6)|~walk_ms[:,None]).astype(float)])
    for window, event, cmd in zip(expected, starts, ramps):
        ms, phase = event[:2].astype(int)
        assert phase==walk[:window].sum()*50
        out, stay = groups(phase)
        guard = mode in ("guard","boost","feedback","memory","veto") and abs(event[3]-event[2])>.4 and abs(event[3])>.6
        duration = 500 if mode=="turn" or guard else 100
        assert event[4]==duration
        u = np.minimum(1.,np.arange(1,501)/duration)
        np.testing.assert_allclose(cmd[:,1],event[2]+(cmd[:,0]-event[2])*u*u*(3-2*u), atol=1e-10)
        np.testing.assert_allclose([cmd[-1,0],cmd[-1,1]],c[window,1], atol=1e-9)
        np.testing.assert_allclose(cmd[:,np.array(stay)+2], 1.)
        if mode=="grip":
            x = np.arange(1,101)/100
            np.testing.assert_allclose(cmd[50:150, np.array(out)+2],
                                       np.tile((1-x*x*(3-2*x))[:,None],(1,3)),atol=1e-10)
            nominal[ms+6:ms+16,out] = (1-x*x*(3-2*x))[9::10,None]
        np.testing.assert_allclose(cmd[9::10,2:],sensor[ms+1:ms+51,:,3])
        rows.append([seed,mode,ms,phase,*event[2:],up[ms],up[ms:ms+101].min(),
                     np.max(np.abs(np.diff(np.r_[event[2],cmd[:,1]])))])
    np.testing.assert_allclose(sensor[:,:,3],nominal,atol=1e-10)
    return rows


def audit(data, modes, commands=None):
    rows = [r for seed in SEEDS for mode in modes for r in verify(data,seed,mode)]
    restarts = pd.DataFrame(rows,columns="seed mode start gait origin turn duration up minimum max_step".split())
    d,e,g = score(data,modes,commands)
    d["upright_pause"] = d.upright & d.pause
    for mode in modes:
        mask = (g.panel=="A59") & (g.criterion=="pause") & (g["mode"]==mode)
        g.loc[mask, "observed"] = d.loc[d["mode"]==mode,"upright_pause"].sum()
    g["passed"] = g.observed >= g.required
    d["loss_ms"] = [next(iter(np.flatnonzero(data[f"{s}_{m}_up"]<.8)+1),-1)
                    for s,m in zip(d.seed,d["mode"])]
    return dict(histories=d,epochs=e,gates=g,restarts=restarts)


def publish(exp, modes, commands=None):
    base = f"docs/phase2-a{exp}-"
    data = load(exp, modes)
    frames = audit(data, modes, commands)
    for mode in modes:
        np.savez_compressed(base+mode+".npz", **{k:v for k,v in data.items() if k.split("_")[1]==mode})
    for name, frame in frames.items():
        frame.to_csv(base+name+".csv", index=False)
    d,g,r = frames["histories"],frames["gates"],frames["restarts"]
    print(g[g.panel=="A59"].pivot(index="mode", columns="criterion", values="observed").round(4).to_string())
    print(d.groupby("mode").agg({"speed":"median","full":"sum","timely":"sum"}))
    print(d[~d.upright][["seed","mode","loss_ms","min_ms"]])
    print(r[(r.seed==657014)&(r.start==1550)].to_string(index=False))


if __name__=="__main__":
    publish(68, MODES)
