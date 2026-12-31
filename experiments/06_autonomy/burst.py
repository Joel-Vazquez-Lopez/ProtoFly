"""A81. Suppress conflicting commands or briefly retain an observed motor burst."""
import sys
import numpy as np
import pandas as pd
from reversal_gate import Controller
from irregular_body import signals
from noisy import BASE as REF, SEEDS, WINDOWS, schedule
from pooled_pause import commands as baseline
from handover import path, simulate

BASE = "docs/phase2-a81-"
MODES = ("veto","memory")


def commands(seed, mode):
    d = baseline(seed)
    _,x,l,r = signals(seed, REF, WINDOWS)
    gate = Controller("sensory")
    last, stored, age = 0, 0., 0
    updates = []
    for v,a,b in zip(x,l,r):
        side = int(np.sign(a-b)) if a+b>=1 and abs(a-b)>=.4*(a+b) else 0
        coherent = side!=0 and last==side
        if not coherent:
            stored,age = 0.,0
        veto = coherent and side*v<0
        target = 0. if veto else v
        memory = False
        if side*v>0:
            stored,age = v,0
        elif coherent and mode=="memory" and stored and age<3:
            age += 1
            target = stored*.75**age
            memory = True
        last = side
        clear,tau,turn = gate.update(target,a,b)
        updates.append((target,clear,tau,turn,veto,memory))
    values = np.asarray(updates)
    for i,key in enumerate(["target","clear_turn","turn_tau","turn","veto","carry"]):
        col = np.r_[.1 if key=="turn_tau" else 0.,values[:,i]]
        d[key] = col.astype(bool) if key in ("clear_turn","veto","carry") else col
    np.testing.assert_array_equal(d.target.to_numpy()[1:][l+r==0], x[l+r==0])
    return d


def screen():
    rows,changes = [],[]
    for seed in SEEDS:
        b = baseline(seed).iloc[1:]
        for mode in MODES:
            d = commands(seed,mode).iloc[1:]
            np.testing.assert_array_equal(d.walking,b.walking)
            np.testing.assert_array_equal(d.clear_turn,b.clear_turn)
            for i in np.flatnonzero(d.target!=b.target):
                changes.append([seed,mode,i,b.target.iloc[i],d.target.iloc[i],d.veto.iloc[i],d.carry.iloc[i]])
            for j,(i,k,side,*_) in enumerate(schedule(seed)[:-2]):
                w = b.walking.to_numpy()[i:k]
                rows.append([seed,mode,j,side,side*b.turn.to_numpy()[i:k][w].sum(),
                             side*d.turn.to_numpy()[i:k][w].sum()])
    scores = pd.DataFrame(rows,columns="seed mode epoch side before after".split())
    return dict(screen=scores,substitutions=pd.DataFrame(changes,columns="seed mode window raw target veto carry".split()))


def passed(q):
    r = q[q.epoch>0]
    b,a = (r.groupby("side")[key].apply(lambda x:(x>0).sum()) for key in ["before","after"])
    init = q[q.epoch==0]
    return a.sum()>=b.sum()+5 and (a>=b).all() and (init.after>0).sum()>=(init.before>0).sum()


if __name__=="__main__":
    if len(sys.argv)==1:
        f=screen()
        for name,d in f.items():
            d.to_csv(BASE+name+".csv", index=False)
        for mode,h in f["screen"].groupby("mode"):
            print(mode,passed(h),h.assign(initial=h.epoch==0,b=h.before>0,a=h.after>0).groupby(["initial","side"])[["b","a"]].sum())
        print(f["substitutions"].groupby("mode")[["veto","carry"]].sum())
    else:
        seed = int(sys.argv[1])
        assert seed in SEEDS
        for mode,h in pd.read_csv(BASE+"screen.csv").groupby("mode"):
            if passed(h) and not path(81,seed,mode).exists():
                simulate(seed,mode,81,commands(seed,mode))
