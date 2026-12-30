"""A53. Trace spike, filter and body signs, then test matched interventions."""
import numpy as np
import pandas as pd
from gait_replay import commands,TURN,SEEDS
from right_replay import onset,modes,path,MISSES

BASE = "docs/phase2-a53-"


def load():
    return {f"{tag}_{seed}_{m}":pd.read_csv(path(tag,seed,m),float_precision="round_trip").to_numpy()
            for tag in ("a39","a42") for seed in SEEDS for m in modes(tag,seed)}


def yaw(a,k):
    y = np.unwrap(a[:,5])
    return y[k+10]-y[k]


def audit(data):
    with np.load("docs/phase2-a52-body.npz") as f:
        orig = dict(f)
    summary = pd.read_csv("docs/phase2-a52-summary.csv")
    summary = summary[summary["mode"]=="original_gate"].set_index(["sequence","seed"])
    stages,rows = [],[]
    for tag in ("a39","a42"):
        for seed in SEEDS:
            pre = f"{tag}_{seed}_"
            a = orig[pre+"original_gate"]
            ref = summary.loc[tag,seed]
            start = onset(tag,seed)
            assert (start==40)==ref.left_first
            d = commands(tag,seed,"original_gate")
            with np.load(f"docs/phase2-a51-{tag}-{seed}-0.25.npz") as f:
                t,r = f["t"],f["root"]
            l,h = [np.histogram(t[r==TURN["DNa02"][side]],np.arange(141)*500)[0] for side in ("left","right")]
            raw = l-h
            target = np.clip(.4*raw,-1,1)
            np.testing.assert_array_equal(target,d.target.to_numpy()[1:])
            # Each motor step uses the updated filter value, including step 500.
            filt = target[:,None]+(a[:-1,1]-target)[:,None]*.999**np.arange(1,501)
            np.testing.assert_allclose(filt[:,-1],a[1:,1],rtol=0,atol=1e-10)
            for k in (30,40):
                sl = slice(k,k+10)
                active = d.walking.to_numpy()[1:][sl]
                sign = -1 if k==start else 1
                angle = yaw(a,k)
                np.testing.assert_allclose(angle,ref.yaw_first if k==30 else ref.yaw_second,atol=1e-10)
                vals = dict(spikes=raw[sl].sum(),target=target[sl].mean(),
                            walking_target=target[sl][active].mean() if active.any() else np.nan,
                            filtered=filt[sl].mean(),walking_filtered=filt[sl][active].mean() if active.any() else np.nan,
                            yaw=angle)
                loss = next((name for name,v in vals.items() if not sign*v>1e-12),"none")
                stages.append(dict(sequence=tag,seed=seed,side="right" if sign<0 else "left",
                                   onset=k,walking=active.sum(),initial=a[k,1],**vals,first_loss=loss))
            row = dict(sequence=tag,seed=seed,miss=(tag,seed) in MISSES,original=yaw(a,start))
            assert row["miss"]==(row["original"]>=0)
            for m in modes(tag,seed):
                b = data[pre+m]
                assert b.shape==(start+11,7) and np.isfinite(b).all() and b[:,6].min()>=.8
                np.testing.assert_allclose(b[:,0],np.arange(len(b))*.05,atol=1e-8,rtol=0)
                np.testing.assert_allclose(b[:start+1],a[:start+1],atol=1e-7,rtol=0)
                expected = target[start:start+10].copy()
                if m=="reset":
                    expected = a[start+1:start+11,1]-a[start,1]*.999**(500*np.arange(1,11))
                elif m in ("neutral","full"):
                    expected[:] = 0 if m=="neutral" else -1
                np.testing.assert_allclose(b[start+1:,1],expected,atol=1e-9,rtol=0)
                row[m] = yaw(b,start)
            if row["miss"]:
                row["diagnosis"] = ("inherited" if row["reset"]<0 else "smoothing" if row["bypass"]<0
                                    else "strength_or_timing" if row["full"]<0 else "body_or_walking")
            else:
                row["diagnosis"] = "original_correct"
            rows.append(row)
    results = pd.DataFrame(rows)
    gates = []
    for mode in ("original","reset","bypass","neutral","full"):
        miss = results[results.miss][mode]
        ok = results[~results.miss][mode].dropna()
        gates.append([mode,(miss<0).sum(),(miss<=-.05).sum(),len(ok),(ok<0).sum(),(ok<=-.05).sum()])
    return pd.DataFrame(stages),results,pd.DataFrame(gates,columns="mode right_of_4 robust_of_4 other_n other_right other_robust".split())


if __name__=="__main__":
    data = load()
    stages,rows,gates = audit(data)
    for name,d in zip(["stages","turns","counts"],[stages,rows,gates]):
        d.to_csv(BASE+name+".csv",index=False)
    np.savez_compressed(BASE+"body.npz",**data)
    print(stages[(stages.side=="right")&(stages.yaw>=0)].round(4).to_string(index=False))
    print(rows.round(4).to_string(index=False))
    print(gates.to_string(index=False))
