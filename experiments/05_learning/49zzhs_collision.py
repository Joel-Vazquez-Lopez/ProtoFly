"""Branch on the first successful post-switch visit in each long history."""
from importlib import import_module
import sys

import numpy as np
import pandas as pd

score = import_module("49zzhr_score")
hr = score.hr


def design():
    d = hr.schedule()
    rows = []
    for h,q in d.groupby("history"):
        switch = q[q.event=="switch"].iloc[0]
        for arm,delta in [("control",2),("omit",0)]:
            v = q[q.episode.between(switch.episode+2+delta,switch.episode+5)].copy()
            assert len(v)==4-delta
            v["event"] = "normal"
            if arm=="omit":
                v.loc[v.index[0],"event"] = "omit"
            v["sugar"] = switch.sugar
            v["arm"] = arm
            v["start"] = v.index==v.index[0]
            rows.append(v)
    return pd.concat(rows,ignore_index=True)


if __name__=="__main__":
    block = int(sys.argv[1])
    assert block in [0,1]
    import_module("49zv_taste").main(block,two_spike_events=True,independent_targets=True,long_trio="collision")
