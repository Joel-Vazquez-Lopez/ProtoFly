"""Audit closed-loop steering and apply unchanged A72 gates."""
import numpy as np
import pandas as pd
from handover_report import publish, load
from guard_report import command
from yaw_feedback import MODES, SEEDS

BASE = "docs/phase2-a80-"


def adjustments(data):
    rows = []
    step = np.arange(1,501)
    u = np.minimum(1., np.minimum(step,500-step)/100)
    envelope = u*u*(3-2*u)
    for seed in SEEDS:
        for mode in MODES:
            k = f"{seed}_{mode}_"
            cmd = command(seed,mode)
            a = data[k+"poses"]
            dy = np.diff(np.unwrap(a[:,5]))
            w = cmd.walking.to_numpy()[1:]
            signal = data[k+"effective"]
            assert len(signal)==int(w.sum()) and np.max(abs(signal))<=1+1e-10
            for i,(before,after) in zip(np.flatnonzero(w),signal.transpose(0,2,1)):
                past = dy[i-2:i].sum() if i>=2 else 0
                heading = a[i,1]
                eligible = i>=2 and w[i-2:i].all() and not cmd.clear_turn.iloc[i+1] and abs(heading)>=.1
                active = eligible and (mode=="boost" or heading*past<=0)
                expected = before.copy()
                if active:
                    same = heading*before>0
                    expected[same] += envelope[same]*before[same]*(1-abs(before[same]))
                assert abs(after[-1]-a[i+1,1])<1e-9
                assert np.max(abs(after-expected))<1e-10 and (after*before>=0).all()
                rows.append([seed,mode,i,eligible,active,past,heading,np.max(abs(after-before))])
    return pd.DataFrame(rows,columns="seed mode window eligible active previous_yaw starting_turn peak_change".split())


if __name__=="__main__":
    a = adjustments(load(80,MODES))
    print(a.groupby("mode")[["eligible","active"]].sum())
    a.to_csv(BASE+"changes.csv",index=False)
    publish(80,MODES,command)
