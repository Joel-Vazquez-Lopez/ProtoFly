"""Fixed train crossing bounds for the left CB0631 relay."""
from importlib import import_module
import numpy as np
import pandas as pd

da = import_module("49zzda_exclusion")


def evaluate():
    rows = []
    for tag,panel,h,r,_ in da.inputs():
        z = da.cz.kicks(r)
        w = pd.Series(r["weights"],index=r["source"]).loc[r["spikes"]].to_numpy()
        pos = np.bincount(r["arrivals"],weights=w.clip(min=0),minlength=9000)
        lh = z[3:5].sum(0)
        assert list(da.cz.GROUPS)[2:]==["an","lh_left","lh_right"]
        assert (lh<=0).all() and (z[2]>=0).all()
        v,g = r["v"][0],r["g"][0]
        traces = dict(full=da.replay(v,g,z.sum(0)),no_lh=da.replay(v,g,z.sum(0)-lh),
                      positive=da.replay(v,g,pos),bound=da.replay(max(v,-52),max(g,0),pos),
                      positive_no_an=da.replay(v,g,pos-z[2]))
        np.testing.assert_allclose(traces["full"],r["v"][1:],rtol=0,atol=1e-6)
        assert (np.diff(np.stack(list(traces.values())[:4]),axis=0)>=-1e-9).all()
        assert (traces["positive_no_an"]<=traces["positive"]+1e-9).all()
        for key,x in traces.items():
            hits = np.flatnonzero(x>-45)
            first = 100+hits[0]/10 if hits.size else np.nan
            gap = np.nan if hits.size else -45-x.max()
            rows.append([tag,panel,h,key,bool(hits.size),first,gap])
    d = pd.DataFrame(rows,columns="tag panel history condition crossed first_ms gap".split())
    out = []
    for (tag,key),g in d.groupby(["tag","condition"]):
        a,b = [g[g.panel==s].sort_values("history") for s in ["LB3c","LB3d"]]
        pos = a.crossed.to_numpy()
        passed = pos.sum()>=7 and min(pos[::2].sum(),pos[1::2].sum())>=3 and b.crossed.sum()<=1
        out.append([tag,key,pos.sum(),b.crossed.sum(),a.first_ms.median() if pos.any() else np.nan,b.first_ms.median() if b.crossed.any() else np.nan,
                    a.gap.min(),b.gap.min(),passed])
    return d,pd.DataFrame(out,columns="tag condition sugar other sugar_ms other_ms sugar_gap other_gap passed".split())


if __name__=="__main__":
    d,s = evaluate()
    print(s.to_string(index=False))
    d.to_csv("docs/49zzdb-windows.csv",index=False)
    s.to_csv("docs/49zzdb-summary.csv",index=False)
