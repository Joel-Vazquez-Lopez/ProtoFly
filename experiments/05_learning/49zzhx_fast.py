"""Fresh close omissions with zero older carry after negative sensory evidence."""
from importlib import import_module
from pathlib import Path
import sys

import numpy as np
import pandas as pd


def schedule(freeze=False):
    rng = np.random.default_rng(523000)
    sensory = np.random.default_rng(523001)
    rows = []
    for initial in range(2):
        designs = np.stack([sensory.permutation(4) for _ in range(20)])
        for j,(s1,s2,lag) in enumerate(zip(rng.permutation([5,6,7,8]),rng.permutation([13,14,15,16]),
                                          rng.permutation([1,1,2,2]))):
            h = initial+2*j
            sugar = initial
            for t,combo in enumerate(designs[:,j],1):
                event = "switch" if t in [s1,s2] else "omit" if t in [s1+lag,s2+3-lag] else "normal"
                sugar ^= int(event=="switch")
                rows.append([h,initial,t,523100+20*h+t,combo//2,combo%2,event,sugar])
    d = pd.DataFrame(rows,columns="history initial episode seed layout first event sugar".split()).sort_values(
        ["history","episode"],ignore_index=True)
    assert d.seed.nunique()==len(d)==160 and (d.event=="omit").sum()==16
    assert d.groupby(["initial","episode","layout","first"]).size().eq(1).all()
    path = Path("docs/49zzhx-schedule.csv")
    if freeze:
        for p in Path("docs").glob("49*-*.csv"):
            fields = [k for k in pd.read_csv(p,nrows=0).columns if "seed" in k.lower()]
            if fields:
                for _,col in pd.read_csv(p,usecols=fields).items():
                    assert not pd.to_numeric(col,errors="coerce").isin(d.seed).any(),p
        d.to_csv(path,index=False,mode="x")
    else:
        pd.testing.assert_frame_equal(pd.read_csv(path),d)
    return d


if __name__=="__main__":
    if sys.argv[1]=="freeze":
        print(schedule(True).query("event!='normal'").groupby("history").episode.apply(list))
    else:
        block = int(sys.argv[1])
        assert block in [0,1]
        import_module("49zv_taste").main(block,two_spike_events=True,independent_targets=True,long_trio="fast")
