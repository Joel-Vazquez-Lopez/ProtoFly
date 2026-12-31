"""A73. Compare sign information before and after each steering stage."""
import numpy as np
import pandas as pd
from noisy import SEEDS, BASE as REF, WINDOWS, schedule
from irregular_body import signals
from pooled_pause import commands
from noisy_body import trace
from reversal_gate import Controller

BASE = "docs/phase2-a73-"


def moving_average(d, left, right):
    gate = Controller("sensory")
    recent, turns = [], []
    for row,l,r in zip(d.itertuples(),left,right):
        if row.clear_turn:
            recent = []
        recent = recent[-2:]+[row.target]
        clear, _, turn = gate.update(np.mean(recent),l,r)
        assert clear==row.clear_turn
        turns.append(turn)
    return np.asarray(turns)


def analyze():
    rows = []
    for exp, mode in [(68,"turn"),(72,"guard")]:
        e = pd.read_csv(f"docs/phase2-a{exp}-epochs.csv")
        e = e[e["mode"]==mode].set_index(["seed","epoch"])
        for seed in SEEDS:
            d = (trace(seed,"a56") if exp==68 else commands(seed)).iloc[1:]
            _, _, l,r = signals(seed,REF,WINDOWS)
            avg = moving_average(d,l,r)
            for j,(i,k,side,*_) in enumerate(schedule(seed)[:-2]):
                w = d.walking.to_numpy()[i:k]
                v = side*d.turn.to_numpy()[i:k]
                target = side*d.target.to_numpy()[i:k].sum()
                yaw = e.loc[seed,j].signed_yaw
                reason = "correct"
                if yaw<=0:
                    reason = ("idle" if not w.any() else "motor" if target<=0 else
                              "filter" if v.sum()<=0 else "overlap" if v[w].sum()<=0 else "body")
                first = np.flatnonzero(w & (v>0))
                rows.append([seed,mode,j,side,k-i,w.sum(),w.mean(),d.clear_turn.iloc[i:k].sum(),
                             first[0]*50 if len(first) else -1,side*(l[i:k]-r[i:k]).sum(),target,v.sum(),
                             v[w].sum(),side*avg[i:k][w].sum(),yaw,reason])
    return pd.DataFrame(rows,columns=("seed mode epoch side windows active fraction resets first_positive_ms "
                                       "contrast motor filter_sum walking_sum smoothed yaw reason").split())


if __name__=="__main__":
    a = analyze()
    a.to_csv(BASE+"epochs.csv",index=False)
    print(a[a.epoch>0].groupby(["mode","side","reason"]).size().unstack())
    g = a[a["mode"]=="guard"]
    print(g.assign(before=g.walking_sum>0,after=g.smoothed>0,initial=g.epoch==0).groupby(["initial","side"])[["before","after"]].sum())
