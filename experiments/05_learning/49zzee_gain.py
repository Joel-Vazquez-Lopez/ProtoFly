"""First crossing under selective amplification of recorded CB0542 arrivals."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter

ea = import_module("49zzea_native")
PAIR = [720575940634900855,720575940628972048]


def audit():
    with np.load("docs/49zzea-replay.npz") as f:
        effects,_ = ea.audit(**dict(f))
        native = f["v"][:,0,1000:]
    with np.load("docs/49zzdz-replay.npz") as f:
        events = np.split(f["events"],np.cumsum(f["lengths"])[:-1])
    edges = ea.all_edges()
    ids = pd.Index(edges.source).get_indexer(PAIR)
    np.testing.assert_array_equal(edges.weight.to_numpy()[ids],[7,11])
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    rows = []
    for i,ev in enumerate(events):
        kick = np.zeros((2,9000))
        for j,key in enumerate(ids):
            t = ev[ev[:,0]==key,1]+18-999
            np.add.at(kick[j],t[(t>=0)&(t<9000)],edges.weight.iloc[key]*.275)
        right,left = lfilter([(a-b)/3],[1,-a-b,a*b],kick)
        np.testing.assert_allclose([right.mean(),left.mean()],effects.loc[i,list(map(str,PAIR))].to_numpy(float),
                                   rtol=0,atol=1e-6)
        for side,unit in [("both",right+left),("right",right),("left",left)]:
            use = unit>0
            critical = 1+np.min((-45-native[i,use])/unit[use],initial=np.inf)
            for gain in [1,2,4,8,16]:
                trace = native[i]+(gain-1)*unit
                if gain==1:
                    np.testing.assert_array_equal(trace,native[i])
                hit = np.flatnonzero(trace>-45)
                assert bool(len(hit))==(gain>critical)
                rows.append([*effects.iloc[i,:4],side,gain,critical,bool(len(hit)),
                             100+hit[0]/10 if len(hit) else np.nan])
    d = pd.DataFrame(rows,columns="tag run panel history side gain critical crossed first_ms".split())
    summary = []
    for keys,g in d.groupby(["side","gain","tag","run"]):
        c,t = g.pivot(index="panel",columns="history",values="crossed").loc[["LB3c","LB3d"]].to_numpy()
        valid = all(x.sum()>=7 and min(x[::2].sum(),x[1::2].sum())>=3 for x in [c,~t])
        summary.append([*keys,c.sum(),t.sum(),c[::2].sum(),c[1::2].sum(),t[::2].sum(),t[1::2].sum(),valid])
    return d,pd.DataFrame(summary,columns="side gain tag run c d c_even c_odd d_even d_odd passed".split())


if __name__=="__main__":
    d,s = audit()
    print(s.groupby(["side","gain"])[["c","d","passed"]].sum())
    for side,g in d[d.gain==1].groupby("side"):
        gates = g.groupby(["panel","tag","run"]).critical.apply(lambda x:sorted(x)[6 if x.name[0]=="LB3c" else 1])
        print(side,gates.loc["LB3c"].max(),gates.loc["LB3d"].min())
    d.to_csv("docs/49zzee-trials.csv",index=False)
    s.to_csv("docs/49zzee-summary.csv",index=False)
