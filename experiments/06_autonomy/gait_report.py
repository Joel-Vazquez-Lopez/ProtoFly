"""A52. Measure thorax movement and low-count persistence from archived replays."""
import numpy as np
import pandas as pd
from gait_replay import commands,path,MODES,SEEDS
from command_replay import replay

BASE = "docs/phase2-a52-"
EPOCHS = dict(air=(10,30),strong=(30,50),pause=(70,80),final=(120,140))


def load():
    return {f"{tag}_{seed}_{mode}":pd.read_csv(path(tag,seed,mode),float_precision="round_trip").to_numpy()
            for seed in SEEDS for tag in ("a39","a42") for mode in MODES}


def metrics(a):
    assert a.shape==(141,7) and np.isfinite(a).all()
    np.testing.assert_allclose(a[:,0],np.arange(141)*.05,atol=1e-8,rtol=0)
    yaw = np.unwrap(a[:,5])
    angle = (yaw[:-1]+yaw[1:])/2
    delta = np.diff(a[:,2:4],axis=0)
    progress = (delta*np.column_stack([np.cos(angle),np.sin(angle)])).sum(axis=1)
    result = dict(min_up=a[:,6].min(),yaw_first=yaw[40]-yaw[30],yaw_second=yaw[50]-yaw[40])
    for name,(i,j) in EPOCHS.items():
        result[name+"_forward"] = progress[i:j].sum()
        result[name+"_path"] = np.linalg.norm(delta[i:j],axis=1).sum()
        result[name+"_distance"] = np.linalg.norm(a[j,2:4]-a[i,2:4])
    return result


def audit(data):
    reference = pd.read_csv("docs/phase2-a51-summary.csv").set_index(["sequence","seed"])
    rows = []
    for tag in ("a39","a42"):
        for seed in SEEDS:
            ref = reference.loc[tag,seed]
            sign = 1 if (seed%2==1)==(tag=="a39") else -1
            for mode in MODES:
                a = data[f"{tag}_{seed}_{mode}"]
                d = commands(tag,seed,mode)
                np.testing.assert_allclose(a[:,1],d.turn,atol=1e-8,rtol=0)
                x = d.forward.to_numpy()[1:]
                active = d.walking.to_numpy()[1:]
                target = d.target.to_numpy()[1:]
                good = target[30:50]*np.repeat([sign,-sign],10)>0
                if mode==MODES[0]:
                    np.testing.assert_array_equal(active,replay(x))
                    assert active[30:50].sum()==ref.cue_walk and active[70:80].sum()==ref.before
                    assert (active[30:50]&good).sum()==ref.joint and active[120:].sum()==ref.post3
                    assert x[30:50].sum()==ref.cue_spikes and x[10:30].sum()==ref.air_spikes
                else:
                    np.testing.assert_array_equal(active,x>=4)
                    np.testing.assert_array_equal(a[:,1],data[f"{tag}_{seed}_{MODES[0]}"][:,1])
                m = metrics(a)
                for name in ("air","strong"):
                    i,j = EPOCHS[name]
                    counts = x[i:j][active[i:j]]
                    m[name+"_walk"] = len(counts)
                    m[name+"_start"] = sum(counts>=4)
                    m[name+"_maintain"] = sum((counts>=2)&(counts<4))
                    m[name+"_low"] = sum(counts<2)
                m["upright"] = m["min_up"]>=.8
                m["advance"] = m["air_forward"]>0 and m["strong_forward"]>=max(1.,.5*m["air_forward"])
                m["steer"] = m["yaw_first"]*sign>0 and m["yaw_second"]*sign<0
                m["pause"] = m["pause_path"]<=.1*m["air_path"]
                m["restart"] = m["air_forward"]>0 and m["final_forward"]>=.5*m["air_forward"]
                m["passed"] = all(m[k] for k in ("upright","advance","steer","pause","restart"))
                rows.append(dict(sequence=tag,seed=seed,mode=mode,left_first=sign==1,**m))
    d = pd.DataFrame(rows)
    original,control = [d[d["mode"]==mode].set_index(["sequence","seed"]) for mode in MODES]
    gain = original.strong_forward-control.strong_forward
    held = original.strong_maintain+original.strong_low
    criteria = [
        ("held_fraction",held.sum()/original.strong_walk.sum(),.25),
        ("held_runs",(held>0).sum(),12),
        ("physical_a39",original.loc["a39"].passed.sum(),6),
        ("physical_a42",original.loc["a42"].passed.sum(),6),
        ("gain_runs",(gain>0).sum(),12),
        ("median_gain_mm",gain.median(),.5)]
    gates = pd.DataFrame(criteria,columns=["criterion","observed","required"])
    gates["passed"] = gates.observed>=gates.required
    return d,gain.rename("forward_gain_mm").reset_index(),gates


if __name__=="__main__":
    data = load()
    d,p,g = audit(data)
    for name,frame in zip(["summary","paired","gates"],[d,p,g]):
        frame.to_csv(BASE+name+".csv",index=False)
    np.savez_compressed(BASE+"body.npz",**data)
    print(g.to_string(index=False))
    print(d.groupby(["mode","sequence"])[["upright","advance","steer","pause","restart","passed"]].sum())
    print(d.groupby("mode")[["air_forward","strong_forward","strong_path","strong_distance","pause_path","final_forward"]].median().to_string())
    print(d.groupby("mode")[[c for c in d if c.endswith(("_walk","_start","_maintain","_low"))]].sum().to_string())
