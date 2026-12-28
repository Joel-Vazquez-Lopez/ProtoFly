"""Fixed train exclusion at silent CB0631."""
from importlib import import_module
import numpy as np
import pandas as pd

cz = import_module("49zzcz_timing")


def replay(v,g,events):
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    x,y = v+52,g
    values = np.empty(len(events))
    for j,k in enumerate(events):
        x,y = a*x+(a-b)*(y+k)/3,b*(y+k)
        values[j] = x-52
    return values


def inputs():
    with np.load("docs/49zzcz-replay.npz") as f:
        data = dict(f)
    d,s = cz.audit(data)
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/49zzcz-windows.csv"))
    pd.testing.assert_frame_equal(s,pd.read_csv("docs/49zzcz-summary.csv"))
    for i,(tag,panel,h) in enumerate(cz.windows()):
        r = {k:data[f"{i}_{k}"] for k in ["v","g","source","weights","arrivals","spikes"]}
        yield tag,panel,h,r,d.iloc[i]


def evaluate():
    rows = []
    for tag,panel,h,r,row in inputs():
        z = cz.kicks(r)
        an = z[list(cz.GROUPS).index("an")]
        assert (an>=0).all()
        v,g = r["v"][0],r["g"][0]
        full = replay(v,g,z.sum(0))
        edited = replay(v,g,z.sum(0)-an)
        np.testing.assert_allclose(full,r["v"][1:],rtol=0,atol=1e-6)
        assert np.all(edited<=full+1e-9)
        np.testing.assert_allclose(full.mean()-edited.mean(),row.an,rtol=0,atol=1e-6)
        rows.append([tag,panel,h,full.mean(),edited.mean(),-45-full.max(),-45-edited.max()])
    d = pd.DataFrame(rows,columns="tag panel history full edited gap edited_gap".split())
    out = []
    for tag,g in d.groupby("tag"):
        a,b = [g[g.panel==s].set_index("history") for s in ["LB3c","LB3d"]]
        diff = a.edited-b.edited
        pos = diff.to_numpy()>0
        even,odd = pos[::2].sum(),pos[1::2].sum()
        out.append([tag,diff.mean(),pos.sum(),even,odd,a.edited_gap.min(),b.edited_gap.min(),
                    (a.edited_gap<=1).sum(),diff.mean()>=.1 and pos.sum()>=7 and min(even,odd)>=3])
    return d,pd.DataFrame(out,columns="tag gain positive even odd sugar_gap other_gap near contrast".split())


if __name__=="__main__":
    d,s = evaluate()
    print(s.to_string(index=False))
    d.to_csv("docs/49zzda-windows.csv",index=False)
    s.to_csv("docs/49zzda-summary.csv",index=False)
