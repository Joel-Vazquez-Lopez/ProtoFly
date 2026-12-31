"""A76. Partition signed yaw errors and compare directional response by gait phase."""
import numpy as np
import pandas as pd
from noisy import SEEDS, schedule
from coordination_report import motion

BASE = "docs/phase2-a76-"


def analyze():
    prior = pd.read_csv("docs/phase2-a73-epochs.csv").query('mode=="guard"').set_index(["seed","epoch"])
    windows, misses = [], []
    with np.load("docs/phase2-a72-guard.npz") as f:
        for seed in SEEDS:
            k = f"{seed}_guard_"
            dy,_,_ = motion(f[k+"poses"])
            c = f[k+"control"]
            starts = {int(r[0]/50):r[-1]==500 for r in f[k+"restarts"]}
            for j,(i,end,side,*_) in enumerate(schedule(seed)[:-2]):
                for t in range(i,end):
                    v = c[t,1]
                    windows.append([seed,j,t,side,dy[t],side*dy[t],bool(c[t,3]),v,
                                    t in starts,starts.get(t,False),int(c[:t,3].sum())%2*50])
                row = prior.loc[seed,j]
                y = dy[i:end]*side
                assert abs(y.sum()-row.yaw)<1e-9
                if j==0 or row.reason!="body" or side<0:
                    continue
                w = c[i:end,3].astype(bool)
                s = side*c[i:end,1]
                pos = w & (s>0)
                assert pos.any()
                why = "supportive" if y[pos].sum()<=0 else "opposing" if y[w].sum()<=0 else "held"
                misses.append([seed,j,pos.sum(),s[pos].sum(),y[pos].sum(),y[w&~pos].sum(),
                               y[~w].sum(),y.sum(),why])
    d = pd.DataFrame(windows,columns="seed epoch window side yaw aligned walk turn restart guard phase".split())
    m = pd.DataFrame(misses,columns="seed epoch positive strength supportive opposing held total reason".split())
    q = d[d.walk & (d.turn.abs()>=.05)].copy()
    q["band"] = pd.cut(q.turn.abs(),[.05,.25,.5,.75,1.00001],right=False,labels=["low","medium","high","top"])
    q["response"] = np.sign(q.turn)*q.yaw
    bins = []
    for (band,phase,start),h in q.groupby(["band","phase","restart"],observed=True):
        l,r = h[h.turn>0].response,h[h.turn<0].response
        bins.append([str(band),phase,start,len(l),len(r),l.median(),r.median(),
                     min(len(l),len(r))>=10,l.median()<r.median()])
    b = pd.DataFrame(bins,columns="band phase restart left_n right_n left right comparable left_lower".split())
    return dict(windows=d,misses=m,bands=b)


if __name__=="__main__":
    f = analyze()
    for name,d in f.items():
        d.to_csv(BASE+name+".csv",index=False)
    m = f["misses"]
    print(m.round(3).to_string(index=False))
    print(f["bands"].query("comparable").round(3).to_string(index=False))
