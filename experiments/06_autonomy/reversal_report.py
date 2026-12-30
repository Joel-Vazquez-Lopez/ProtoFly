"""A54. Score both symmetric controller variants and the archived A52 baseline."""
import numpy as np
import pandas as pd
from reversal_gate import RULES,SEEDS,trace,path
from gait_report import metrics
from right_replay import MISSES

BASE = "docs/phase2-a54-"


def load():
    return {f"{tag}_{seed}_{rule}":pd.read_csv(path(tag,seed,rule),float_precision="round_trip").to_numpy()
            for tag in ("a39","a42") for seed in SEEDS for rule in RULES}


def audit(data):
    with np.load("docs/phase2-a52-body.npz") as f:
        orig = dict(f)
    reference = pd.read_csv("docs/phase2-a52-summary.csv")
    reference = reference[reference["mode"]=="original_gate"].set_index(["sequence","seed"])
    rows,events = [],[]
    for tag in ("a39","a42"):
        for seed in SEEDS:
            label = f"{tag}_{seed}_"
            baseline = orig[label+"original_gate"]
            ref = reference.loc[tag,seed]
            for rule in ("original",*RULES):
                a = baseline if rule=="original" else data[label+rule]
                if rule!="original":
                    d = trace(tag,seed,rule)
                    np.testing.assert_allclose(a[:,1],d.turn,atol=1e-8,rtol=0)
                    triggered = d.clear_turn|(d.turn_tau<.1)
                    ticks = d.step[triggered].tolist()
                    prefix = ticks[0] if ticks else len(a)
                    np.testing.assert_allclose(a[:prefix],baseline[:prefix],atol=1e-7,rtol=0)
                    for k in ticks:
                        events.append([tag,seed,rule,k-1,d.target[k],d.turn[k-1],d.turn[k]])
                m = metrics(a)
                left,right = (m["yaw_first"],m["yaw_second"]) if ref.left_first else (m["yaw_second"],m["yaw_first"])
                m.update(left=left,right=right,second=-m["yaw_second"] if ref.left_first else m["yaw_second"],
                         miss=(tag,seed) in MISSES)
                m["upright"] = m["min_up"]>=.8
                m["advance"] = m["air_forward"]>0 and m["strong_forward"]>=max(1.,.5*m["air_forward"])
                m["steer"] = left>0>right
                m["pause"] = m["pause_path"]<=.1*m["air_path"]
                m["restart"] = m["air_forward"]>0 and m["final_forward"]>=.5*m["air_forward"]
                m["passed"] = all(m[k] for k in ("upright","advance","steer","pause","restart"))
                if rule=="original":
                    assert m["miss"]==(right>=0) and m["passed"]==ref.passed
                rows.append(dict(sequence=tag,seed=seed,rule=rule,**m))
    d = pd.DataFrame(rows)
    gates = []
    for rule in RULES:
        s = d[d.rule==rule]
        checks = [("rescued",(s.right[s.miss]<0).sum(),3),("retained",(s.right[~s.miss]<0).sum(),11),
                  ("left",(s.left>0).sum(),15),("reversal",(s.second>0).sum(),14),
                  ("upright",s.upright.sum(),16),("pause",s.pause.sum(),16),
                  ("advance",s.advance.sum(),15),("restart",s.restart.sum(),15),
                  ("full_a39",s[s.sequence=="a39"].passed.sum(),6),
                  ("full_a42",s[s.sequence=="a42"].passed.sum(),6),
                  ("median_ratio",s.strong_forward.median()/reference.strong_forward.median(),.9)]
        gates.extend([rule,k,x,y,x>=y] for k,x,y in checks)
    return d,pd.DataFrame(events,columns="sequence seed rule window target before after".split()),pd.DataFrame(
        gates,columns="rule criterion observed required passed".split())


if __name__=="__main__":
    data = load()
    d,e,g = audit(data)
    for name,frame in zip(["summary","events","gates"],[d,e,g]):
        frame.to_csv(BASE+name+".csv",index=False)
    np.savez_compressed(BASE+"body.npz",**data)
    print(g.to_string(index=False))
    for rule,s in d.groupby("rule"):
        print(rule,"left, right, second, full, median mm",(s.left>0).sum(),(s.right<0).sum(),
              (s.second>0).sum(),s.passed.sum(),s.strong_forward.median())
        print("at least .05 rad",(s.left>=.05).sum(),(s.right<=-.05).sum(),(s.second>=.05).sum())
        print(s[~s.passed][["sequence","seed","left","right","advance","pause","restart"]].round(3).to_string(index=False))
    print(e.groupby("rule").window.agg(["count","min","max"]))
