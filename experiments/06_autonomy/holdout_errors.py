"""A78. Frozen diagnostic applied after A75 scoring."""
import numpy as np
import pandas as pd
from irregular_body import signals
from coordination_report import motion
from holdout import BASE as REF, INPUT, WINDOWS, chosen, commands
from independent import schedule

BASE = "docs/phase2-a78-"


def analyze():
    h = pd.read_csv(REF+"histories.csv")
    e = pd.read_csv(REF+"epochs.csv").set_index(["seed","mode","epoch"])
    cases, pauses = [], []
    for mode in ["original",chosen()]:
        with np.load(REF+mode+".npz") as f:
            for row in h[h["mode"]==mode].itertuples():
                seed = row.seed
                k = f"{seed}_{mode}_"
                plan = schedule(seed)
                d = commands(seed,mode).iloc[1:]
                _,_,l,r = signals(seed,INPUT,WINDOWS)
                w = d.walking.to_numpy()
                dy,_,drift = motion(f[k+"poses"])
                first,end = plan[0][0],plan[-1][1]
                before, test, after = slice(first-20,first),slice(end-10,end),slice(end,end+20)
                pauses.append([seed,mode,w[before].sum(),w[test].sum(),w[after].sum(),
                               ((d.baseline.to_numpy()!=w)&(l+r==0)).sum(),
                               not w[test].any(),drift[test][w[test]].sum(),drift[test][~w[test]].sum()])
                for j,(i,z,side,*_) in enumerate(plan[:-2]):
                    if not j:
                        continue
                    walk = w[i:z]
                    y = dy[i:z]*side
                    turn = d.turn.to_numpy()[i:z]*side
                    motor = d.target.to_numpy()[i:z].sum()*side
                    assert abs(y.sum()-e.loc[seed,mode,j].signed_yaw)<1e-9
                    reason = "correct"
                    if y.sum()<=0:
                        reason = ("idle" if not walk.any() else "motor" if motor<=0 else
                                  "filter" if turn.sum()<=0 else "overlap" if turn[walk].sum()<=0 else "body")
                    supportive = y[walk & (turn>0)].sum()
                    opposing = y[walk & (turn<=0)].sum()
                    held = y[~walk].sum()
                    part = ""
                    if reason=="body":
                        part = "supportive" if supportive<=0 else "opposing" if supportive+opposing<=0 else "held"
                    cases.append([seed,mode,j,side,walk.sum(),motor,turn.sum(),turn[walk].sum(),y.sum(),
                                  reason,supportive,opposing,held,part or "na",0<y.sum()<.05,
                                  0<row.loss_ms<=i*50,0<row.loss_ms<=z*50])
    return dict(errors=pd.DataFrame(cases,columns=("seed mode epoch side walking motor filtered active yaw reason "
                "supportive opposing held partition weak after_loss loss_by_end").split()),
                pauses=pd.DataFrame(pauses,columns=("seed mode before during after silent_changes clean "
                                                     "walking_drift passive_drift").split()))


if __name__=="__main__":
    f = analyze()
    for name,d in f.items():
        d.to_csv(BASE+name+".csv",index=False)
    m = f["errors"]
    print(m.groupby(["mode","side","reason"]).size().unstack())
    print(m.groupby("mode")[["weak","after_loss","loss_by_end"]].sum())
    print(m[m.reason=="body"].groupby(["mode","partition"]).size())
    print(f["pauses"].groupby("mode").sum().to_string())
