"""A60. Compare contact and body motion in matched pre-instability windows."""
import numpy as np
import pandas as pd
from reflex import BASE,SEEDS,MODES,path,trace
from stance_report import audit as score

FALLS = [(657014,"blend"),(657014,"ramp"),(657011,"ramp")]


def collect():
    data = {}
    for seed,mode in [(s,m) for s in SEEDS for m in MODES]+FALLS[1:]:
        with np.load(path(seed,mode)) as f:
            for k,v in f.items():
                data[f"{seed}_{mode}_{k}"] = v
    return data


def measurements(data,seed,mode):
    prefix = f"{seed}_{mode}_"
    s = data[prefix+"sensor"]
    assert s.shape==(12001,25) and np.isfinite(s).all()
    assert len(set(data[prefix+"legs"]))==6
    assert np.isin(s[:,7:13],[0,1]).all() and (s[:,13:19]>=0).all()
    up = 1-2*(s[:,1]**2+s[:,2]**2)
    np.testing.assert_allclose(up[1:],data[prefix+"up"],atol=1e-10)
    q = s[:,:4]
    omega = 2000*np.arccos(np.clip(abs((q[1:]*q[:-1]).sum(axis=1)),0,1))
    np.testing.assert_allclose(omega,s[1:,5],atol=1e-4)
    contacts = s[:,7:13].sum(1)
    assert contacts.max()>0 and s[:,13:19].max()>0
    if mode=="feedback":
        w = np.repeat(data[prefix+"control"][:,3].astype(bool),50)
        risk = np.maximum.reduce([(.95-up)/.12,(3-contacts)/3,(s[:,5]-10)/20])
        desired = 1-.45*risk[:-1].clip(0,1)
        prior = s[:-1,6]
        expected = np.where(w,desired+(prior-desired)*np.exp(-.1),prior)
        np.testing.assert_allclose(expected,s[1:,6],rtol=0,atol=1e-12)
        avg = (desired+(prior-desired)*np.mean(np.exp(-np.arange(1,11)/100)))[w].mean()
        np.testing.assert_allclose(avg,data[prefix+"mean_scale"],atol=1e-10)
        np.testing.assert_allclose(data[f"{seed}_fixed_sensor"][:,6],avg,atol=1e-10)
    return dict(mean_scale=float(data[prefix+"mean_scale"]),mean_legs=contacts[1:].mean(),
                low_contact=(contacts[1:]<3).mean(),airborne=(contacts[1:]==0).mean(),
                mean_omega=s[1:,5].mean(),inverted=up.min()<0)


def interval(sensor,index):
    s = sensor[index-50:index]
    count = s[:,7:13].sum(1)
    gap = np.diff(np.r_[-1,np.flatnonzero(count),len(count)])-1
    return dict(legs=count.mean(),low=(count<3).mean(),zero_ms=(count==0).sum(),longest_ms=gap.max(),
                force=s[:,13:19].sum(1).mean(),peak=s[:,5].max(),rise=s[-1,4]-s[0,4],adhesion=s[:,19:].sum(1).mean())


def diagnosis(data,histories):
    out = []
    stable = histories[(histories["mode"]=="blend")&histories.upright].seed
    assert len(stable)==15
    for seed,mode in FALLS:
        prefix = f"{seed}_{mode}_"
        index = int(np.flatnonzero(data[prefix+"up"]<.8)[0])+1
        trial = interval(data[prefix+"sensor"],index)
        median = pd.DataFrame([interval(data[f"{s}_blend_sensor"],index) for s in stable]).median()
        d = trace(seed,"a56")
        w = d.walking.to_numpy()
        events = dict(start=w&~np.r_[False,w[:-1]],stop=~w&np.r_[False,w[:-1]],reset=d.clear_turn.to_numpy())
        timing = {}
        for label,flag in events.items():
            ticks = (np.flatnonzero(flag)-1)*50
            timing[label+"_ago_ms"] = index-ticks[ticks<index][-1] if (ticks<index).any() else np.nan
        out.append(dict(seed=seed,mode=mode,unstable_ms=index,**trial,**median.add_prefix("median_").to_dict(),
                        **timing,support=trial["low"]>=median.low+.20,rotation=trial["peak"]>2*median.peak))
    return pd.DataFrame(out)


def audit(data):
    d,e,g = score(data,MODES)
    measurements_table = pd.DataFrame([measurements(data,s,m) for s,m in zip(d.seed,d["mode"])])
    d = pd.concat([d,measurements_table],axis=1)
    d["upright_pause"] = d.upright&d.pause
    for seed,mode in FALLS[1:]:
        measurements(data,seed,mode)
    return d,e,g,diagnosis(data,d)


if __name__=="__main__":
    data = collect()
    d,e,g,f = audit(data)
    for name,frame in zip(["histories","epochs","gates","falls"],[d,e,g,f]):
        frame.to_csv(BASE+name+".csv",index=False)
    for mode in (*MODES,"ramp"):
        np.savez_compressed(BASE+mode+".npz",**{k:v for k,v in data.items() if k.split("_")[1]==mode})
    print(f.round(3).to_string(index=False))
    print(g[g.panel=="A59"].round(3).to_string(index=False))
    print(d.groupby("mode")[["upright","inverted","upright_pause","full","early","late"]].sum())
    print(d.groupby("mode")[["speed","mean_scale","min_ms","mean_legs"]].median())
    print(d[(~d.upright)|(d.seed==657014)].round(3).to_string(index=False))
