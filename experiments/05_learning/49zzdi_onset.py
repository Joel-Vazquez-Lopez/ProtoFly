"""Exact shared spikes and first panel divergence."""
from importlib import import_module
import numpy as np
import pandas as pd

dh = import_module("49zzdh_transients")
CB = [720575940625867056,720575940631349335]


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    bn = import_module("49zzbn_balanced")
    rows = []
    for panel in dh.PANELS:
        selected = np.array(bn.subtype_roots(panel))
        for tag in dh.TAGS:
            for h in range(8):
                with np.load(f"results/exp49zzdh_49zz{tag}_{panel}_{h}.npz") as r:
                    np.testing.assert_array_equal(roots[r["indices"]],r["roots"])
                    ids = roots[r["cells"]]
                    keep = np.isin(ids,np.r_[CB,selected])
                    rows.append(pd.DataFrame(dict(tag=tag,panel=panel,history=h,root=ids[keep],tick=r["times"][keep],
                                                  sensor=np.isin(ids[keep],selected))))
    return pd.concat(rows,ignore_index=True)


def divergence(a,b):
    return min((tick for tick,root in a^b),default=10000)


def evaluate(extra):
    pam = pd.read_csv("docs/49zzdh-events.csv")
    d = dh.evaluate(pam,pd.read_csv("docs/49zzdh-counts.csv"))
    pd.testing.assert_frame_equal(d,pd.read_csv("docs/49zzdh-summary.csv",dtype={"group":str}))
    assert not extra.duplicated().any()
    assert extra.sensor.eq(~extra.root.isin(CB)).all()
    rows = []
    for tag in dh.TAGS:
        ref = pd.read_csv(f"docs/49zz{tag}-contacts.csv").set_index(["panel","history"])
        for h in range(8):
            def groups(data):
                g = data[(data.tag==tag)&(data.history==h)]
                return [set(zip(q.tick,q.root)) for q in [g[g.panel==s] for s in dh.PANELS]]
            a,b = groups(pam)
            c,e = groups(extra[~extra.sensor])
            s,t = groups(extra[extra.sensor])
            for panel,sensor,detector in zip(dh.PANELS,[s,t],[c,e]):
                r = ref.loc[(panel,h)]
                assert sum(k>=1000 for k,_ in sensor)==r.sensory
                assert [sum(k>=1000 and j==i for k,j in detector) for i in CB]==[r.left,r.right]
            onset = divergence(c,e)
            row = [tag,h,divergence(s,t)/10,onset/10,divergence(a,b)/10,
                   sum(k<onset for k,_ in a),sum(k<onset for k,_ in b)]
            for lo,hi in [(0,1000),(1000,10000)]:
                x,y = [{q for q in z if lo<=q[0]<hi} for z in [a,b]]
                n = len(x)+len(y)
                row.extend([len(x),len(y),len(x&y),2*len(x&y)/n if n else np.nan])
            rows.append(row)
    return pd.DataFrame(rows,columns="tag history sensory_ms cb_ms pam_ms before_c before_d early_c early_d early_shared early late_c late_d late_shared late".split())


if __name__=="__main__":
    extra = collect()
    d = evaluate(extra)
    print(d.to_string(index=False))
    for tag,g in d.groupby("tag"):
        print(tag,g[["sensory_ms","cb_ms","pam_ms","early","late"]].median().to_dict(),
              (g.early>=.8).sum(),(g.pam_ms<g.cb_ms).sum(),g.before_c.sum(),g.before_d.sum())
    extra.to_csv("docs/49zzdi-events.csv",index=False)
    d.to_csv("docs/49zzdi-overlap.csv",index=False)
