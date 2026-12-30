"""A40. Separate recovery persistence, directional response and movement."""
import numpy as np
import pandas as pd
from recovery import GE,SEEDS,groups
from recovery_report import bins
from restart import trace
from replication import audit as replicate, SEEDS as HISTORIES

BASE = "docs/phase2-a40-"


def diagnostics():
    cohort,_ = replicate()
    epochs,windows,failures = [],[],[]
    for row in cohort.itertuples():
        s = row.seed
        j = HISTORIES.index(s)//2*2
        order = SEEDS[(s-1)%2]
        gain = row.gain or 0
        d = trace(s,gain,"a39",HISTORIES[j:j+2]).iloc[1:]
        with np.load(f"docs/phase2-a39-{s}-{gain}.npz") as f:
            r,t = f["root"],f["t"]
        l,h = [bins(t,r,[root]) for root in groups(order)["DNa02"][0][0]]
        ge = t[np.isin(r,GE)]
        y = d.raw.to_numpy()
        states = d.walking.to_numpy()
        windows.extend(zip([s]*140,[gain]*140,np.arange(140),d.forward,states,l,h,y,bins(t,r,GE)))
        if gain:
            off = ~states[-20:]
            transitions = np.diff(np.r_[0,off,0])
            lengths = np.flatnonzero(transitions<0)-np.flatnonzero(transitions>0)
            failures.append([s,row.air<12,row.before>0,not 1<=row.first_bin<=20,row.post3<16,
                             row.improvement<10,not row.steering,row.loss,row.strict,
                             (ge[-1]-40000)/10 if len(ge) else np.nan,
                             (lengths==1).sum(),(lengths>1).sum(),*d.forward.iloc[-20:].to_list()])
        direction = 1 if s%2 else -1
        for start,side in [(30,direction),(40,-direction),(60,-direction),(70,direction)]:
            parts = []
            for a,b in [(0,10),(0,3),(3,10)]:
                sl = slice(start+a,start+b)
                parts.extend([round(side*y[sl].sum(),8),side*(l-h)[sl].sum()])
            epochs.append([s,gain,"strong" if start<50 else "weak",start,side,states[start:start+10].sum(),*parts])
    a = pd.DataFrame(failures,columns="seed no_start no_stop timing duration improvement sign contrast strict last_ge_ms single_off multi_off".split()+
                     [f"forward_{i+1}" for i in range(20)])
    b = pd.DataFrame(epochs,columns="seed gain kind start side walking full spikes early early_spikes late late_spikes".split())
    c = pd.DataFrame(windows,columns="seed gain bin forward walking left right command ge".split())
    return a,b,c


if __name__=="__main__":
    a,b,c = diagnostics()
    for label,d in zip(["failures","cues","windows"],[a,b,c]):
        d.to_csv(BASE+label+".csv",index=False)
    print(a.iloc[:,:12].to_string(index=False))
    print(b[(b.gain>0)&(b.kind=="strong")].to_string(index=False))
