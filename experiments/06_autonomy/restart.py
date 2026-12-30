"""Fresh paired controls and physical restart confirmation."""
import sys
import numpy as np
import pandas as pd
from recovery import FRESH37,SEEDS,generate,groups,walk
from recovery_report import bins
from adapt_report import score
from calibrate import compare
from feedback import FeedbackCalibration
from trim import trims
import steering

GAINS = (0,.25)


def trace(seed,gain,tag="a37",seeds=FRESH37):
    g = groups(SEEDS[seeds.index(seed)])
    with np.load(f"docs/phase2-{tag}-{seed}-{gain}.npz") as f:
        r,t = f["root"],f["t"]
        q = f["pooled"]/int(f["n"])
        assert int(f["scope"])==3395 and len(q)==140
        tick,_ = generate(seed,int(f["n"]),int(f["nl"]))
        np.testing.assert_array_equal(f["applied"],np.bincount(tick//500,minlength=140))
        assert not f["applied"][80:].any()
    forward = bins(t,r,g["DNg100"][0][0])
    walking = walk(forward)
    l,right = [bins(t,r,[root]) for root in g["DNa02"][0][0]]
    raw,y = compare(l,right,q,FeedbackCalibration)
    trim = np.mean(list(trims().values()))
    target = np.clip(y+walking*trim,-1,1)
    with np.load("docs/phase2-withdraw.npz") as f:
        dt = float(f["dt"])
    retain = (1-dt/.1)**round(.05/dt)
    turn = [0.]
    for x in target:
        turn.append(x+(turn[-1]-x)*retain)
    return pd.DataFrame(dict(step=np.arange(141),walking=np.r_[False,walking],target=np.r_[0,target],
                             turn=turn,forward=np.r_[0,forward],raw=np.r_[0,raw],sensory=np.r_[0,q]))


def neural(tag="a37",seeds=FRESH37):
    d = score(tag,GAINS,seeds)
    for i,row in d.iterrows():
        a = trace(row.seed,row.gain if row.gain else 0,tag,seeds)
        ref = d[(d.seed==row.seed)&(d.gain==0)].iloc[0]
        contrast = ref.left-ref.right
        ratio = (row.left-row.right)/contrast if contrast>0 else np.nan
        weak = a.raw.iloc[61:81].to_numpy().reshape(2,10).sum(1)
        if row.seed==seeds[0]:
            weak = weak[::-1]
        d.loc[i,["weak_l","weak_r","final_forward","contrast_ratio","improvement"]] = [
            *weak,a.forward.iloc[121:].sum(),ratio,row.post3-ref.post3]
    d["passed"] = d.restart&d.steering&(d.improvement>=10)
    d["loss"] = d.contrast_ratio<.75
    return d


def key(seed,gain):
    return f"a38-{seed}-{gain}"


def body(data):
    rows = []
    for seed in FRESH37:
        for gain in GAINS:
            a = data[key(seed,gain)]
            d = trace(seed,gain)
            assert a.shape==(141,7) and np.isfinite(a).all() and a[:,6].min()>=.8
            np.testing.assert_allclose(a[:,0],d.step*.05,rtol=0,atol=1e-7)
            np.testing.assert_allclose(a[:,1],d.turn,rtol=0,atol=1e-8)
            start = np.flatnonzero(d.walking.to_numpy()[81:])
            delay = start[0]+1 if len(start) else -1
            parts = []
            for lo,hi in [(70,80),(80,100),(100,120),(120,140)]:
                xy = a[lo:hi+1,2:4]
                parts.extend([d.walking.iloc[lo+1:hi+1].sum(),np.linalg.norm(np.diff(xy,axis=0),axis=1).sum(),
                              np.linalg.norm(xy[-1]-xy[0])])
            if not gain:
                ref = parts[-2]
            passed = (parts[0]==0 and parts[1]<=1 and 0<delay<=20 and parts[-3]>=16
                      and parts[-2]>=5 and parts[-2]>=ref+5)
            rows.append([seed,gain,delay,a[:,6].min(),*parts,passed])
    cols = [f"{k}_{j}" for k in ["stop","post1","post2","post3"] for j in ["bins","path","displacement"]]
    return pd.DataFrame(rows,columns=["seed","gain","first_bin","min_up",*cols,"passed"])


if __name__=="__main__":
    arg = sys.argv[1]
    if arg=="neural":
        d = neural()
        d.to_csv("docs/phase2-a37-summary.csv",index=False)
    elif arg=="body":
        data = {key(s,g):pd.read_csv(f"results/phase2_{key(s,g)}_body.csv",float_precision="round_trip").to_numpy()
                for s in FRESH37 for g in GAINS}
        d = body(data)
        np.savez_compressed("docs/phase2-a38.npz",**data)
        d.to_csv("docs/phase2-a38-summary.csv",index=False)
    else:
        for g in GAINS:
            steering.simulate(key(int(arg),g),trace(int(arg),g),{"body":1})
        sys.exit()
    print(d.round(3).to_string(index=False))
