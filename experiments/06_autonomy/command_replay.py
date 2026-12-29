"""A12. Apply the original start/stop thresholds continuously across withdrawal."""
import numpy as np
import pandas as pd
from recurrent_report import counts
from matched import groups,SEEDS


def replay(forward):
    low = 0
    walking = False
    states = []
    for value in forward:
        low = low+1 if value<2 else 0
        walking = (walking and low<2) or value>=4
        states.append(walking)
    return np.array(states,dtype=bool)


def audit():
    rows = []
    for seed in SEEDS:
        g = groups(seed)
        for tag,mode,sides in [("a09","intact",["none"]),("a10","intact",["left","right"]),
                               ("a11","gate",["left","right"])]:
            summary = pd.read_csv(f"docs/phase2-{tag}-summary.csv")
            summary = summary[summary.seed==seed]
            if "mode" in summary:
                summary = summary[summary["mode"]==mode]
            for side in sides:
                suffix = {"a09":"intact","a10":"intact-"+side,"a11":side}[tag]
                with np.load(f"docs/phase2-{tag}-{seed}-{suffix}.npz") as f:
                    r,t = f["root"],f["t"]
                forward = counts(r,t,g["DNg100"][0]).sum(0)
                l,right = counts(r,t,g["DNa02"][0])[:,10:]
                walking = replay(forward)
                if side=="none":
                    ref = summary.iloc[0]
                    assert forward[:10].sum()==ref.on_walk
                    expected = ref.off_walk,ref.off_l,ref.off_r
                    prefix = forward[:10]
                else:
                    ref = summary[summary.high==side].iloc[0]
                    expected = ref.forward,ref.left,ref.right
                    np.testing.assert_array_equal(forward[:10],prefix)
                np.testing.assert_array_equal([forward[10:].sum(),l.sum(),right.sum()],expected)
                active = walking[10:]
                target = np.clip(.4*(l-right),-1,1)[active].sum()
                stops = np.flatnonzero(~active)
                correct = side=="none" or (target>0 if side=="left" else target<0)
                rows.append([seed,tag,side,walking[:10].sum(),active.sum(),
                             stops[0]+1 if stops.size else -1,target,active.sum()>=8 and correct])
    return pd.DataFrame(rows,columns="seed test high before after first_off_bin walking_target passed".split())


if __name__=="__main__":
    d = audit()
    print(d.to_string(index=False))
    d.to_csv("docs/phase2-a12-summary.csv",index=False)
