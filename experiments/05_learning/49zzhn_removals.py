"""Nonempty subsets of the three passing CB0631 inputs."""
from importlib import import_module
import sys

import numpy as np
import pandas as pd

hm = import_module("49zzhm_integral")
read = hm.read
MASKS = ((np.arange(1,8)[:,None]>>np.arange(3))&1)
NAMES = ["subset"+str(i) for i in range(1,8)]


def freeze():
    controls = [p.sum(0) for _,_,y,p,_,_ in hm.records("hd",True) if not y]
    assert len(controls)==16
    return pd.DataFrame([np.max(controls@MASKS.T,axis=0)],columns=NAMES)


def audit():
    lock = read("hn-lock")
    pd.testing.assert_frame_equal(lock,freeze(),check_dtype=False)
    rows = []
    for tag in ["hd","he"]:
        for label,h,y,p,t,_ in hm.records(tag):
            score = p.cumsum(0)@MASKS.T
            hit = score>lock.to_numpy()
            latency = np.where(hit.any(0),(t[hit.argmax(0)]+19)/10,-1)
            rows.append([label,h,y,*score[-1],*hit.any(0),*latency])
    d = pd.DataFrame(rows,columns=["group","history","reward",*NAMES]+[k+"_hit" for k in NAMES]+[k+"_ms" for k in NAMES])
    ref = read("hm-trials")
    for a,b in zip(["subset7","subset7_hit","subset7_ms"],["trio","trio_hit","latency_ms"]):
        np.testing.assert_array_equal(d[a],ref[b])
    s = hm.gates(d,NAMES)
    stats = []
    for name in NAMES:
        hit = d[name+"_hit"]
        stats.append([name,lock[name].item(),hit[d.reward].sum(),hit[~d.reward].sum(),
                      (d[name]==lock[name].item()).sum(),d.loc[hit&d.reward,name+"_ms"].median(),
                      s.loc[s.feature==name,"passed"].all(),(hit==d.reward).all()])
    return d,s,pd.DataFrame(stats,columns="feature threshold hits errors ties median_ms passed perfect".split())


if __name__=="__main__":
    if "--freeze" in sys.argv:
        freeze().to_csv("docs/49zzhn-lock.csv",index=False)
    else:
        d,s,g = audit()
        print(g.to_string(index=False))
        for key,q in zip(["trials","groups","summary"],[d,s,g]):
            q.to_csv("docs/49zzhn-"+key+".csv",index=False)
