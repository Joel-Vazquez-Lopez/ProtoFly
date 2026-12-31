"""A82. Paired direction and sustained yaw on the A57 development panel."""
import numpy as np
import pandas as pd
from noisy import SEEDS, schedule
from coordination_report import motion

BASE = "docs/phase2-a82-"
ARMS = [(72,"guard"),(80,"boost"),(80,"feedback"),(81,"memory")]


def onset(yaw):
    """First qualifying 50 ms sample in the final uninterrupted run."""
    trace = np.cumsum(yaw)
    below = np.flatnonzero(trace < .05)
    start = int(below[-1]+1) if below.size else 0
    return (start+1)*50 if len(trace)-start >= 3 else -1


def analyze():
    rows, comparisons = [], []
    walking = {}
    for exp,mode in ARMS:
        base = f"docs/phase2-a{exp}-"
        table = pd.read_csv(base+"epochs.csv").query("mode==@mode and epoch>0")
        assert len(table)==135
        lookup = table.set_index(["seed","epoch"],verify_integrity=True)
        with np.load(base+mode+".npz") as f:
            for seed in SEEDS:
                k = f"{seed}_{mode}_"
                dy,_,_ = motion(f[k+"poses"])
                walk = f[k+"control"][:,3]
                np.testing.assert_array_equal(walk,walking.setdefault(seed,walk))
                loss = np.flatnonzero(f[k+"up"]<.8)
                for j,(i,z,side,*_) in enumerate(schedule(seed)[:-2]):
                    if not j:
                        continue
                    ref = lookup.loc[seed,j]
                    y = dy[i:z]*side
                    assert (ref.start,ref.end,ref.side)==(i,z,side)
                    assert abs(y.sum()-ref.signed_yaw)<1e-9
                    assert (y.sum()>0)==ref.correct and (y.sum()>=.05)==ref.robust
                    t = onset(y)
                    rows.append([seed,mode,j,side,y.sum(),y[y>0].sum(),y[y<0].sum(),
                                 ref.correct,ref.robust,t,t>0,not len(loss),
                                 bool(len(loss) and loss[0]<50*i),bool(len(loss) and loss[0]<50*z)])
    d = pd.DataFrame(rows,columns=("seed mode epoch side yaw positive negative correct robust onset_ms "
                                  "sustained upright after_loss loss_by_end").split())
    rng = np.random.default_rng(682000)
    ix = rng.integers(len(SEEDS),size=(10000,len(SEEDS)))
    ref = d.query('mode=="guard"').set_index(["seed","epoch"])
    for _,mode in ARMS[1:]:
        a = d[d["mode"]==mode].set_index(["seed","epoch"])
        pd.testing.assert_series_equal(a.side,ref.side)
        delta = a.sustained.astype(int)-ref.sustained.astype(int)
        per = delta.groupby(level="seed").mean()
        means = per.to_numpy()[ix].mean(axis=1)
        gain = a.correct & ~ref.correct
        diff = ((a.positive-ref.positive)-(a.negative-ref.negative))[gain]
        left,right = [delta[a.side==s].sum() for s in (1,-1)]
        up = a.upright.groupby(level="seed").all().sum()
        passed = up==16 and delta.sum()>=5 and min(left,right)>=0 and (per>0).sum()>(per<0).sum()
        comparisons.append([mode,up,gain.sum(),(ref.correct & ~a.correct).sum(),
                            (diff>1e-12).sum(),(diff < -1e-12).sum(),(diff.abs()<=1e-12).sum(),
                            (delta>0).sum(),(delta<0).sum(),left,right,(per>0).sum(),(per<0).sum(),
                            per.mean(),*np.quantile(means,[.025,.975]),passed])
    c = pd.DataFrame(comparisons,columns=("mode upright gain loss more_positive less_negative tied "
                     "sustained_gain sustained_loss left_delta right_delta improved worsened "
                     "mean lower upper passed").split())
    return dict(epochs=d,comparisons=c)


if __name__=="__main__":
    frames = analyze()
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv",index=False)
    print(frames["epochs"].groupby(["mode","side"])[["correct","robust","sustained","after_loss","loss_by_end"]].sum())
    print(frames["comparisons"].to_string(index=False))
