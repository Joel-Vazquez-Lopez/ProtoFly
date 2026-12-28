"""First live decision changes under identical prior reinforcement."""
from importlib import import_module

import numpy as np
import pandas as pd

gj = import_module("49zzgj_fresh")


def audit():
    b,_,x = gj.paired.data("gj")
    d,_,a = gj.paired.data("gk")
    z = pd.read_csv("docs/49zzgk-comparison.csv",float_precision="round_trip")
    assert len(z)==len(d)==len(b)==156
    ix = set()
    for h in range(8):
        q = d[d.history==h]
        for arm in ["move","omit","stay"]:
            for i in q[q.arm.isin(["prefix",arm])].index:
                if d.chosen[i]!=b.chosen[i]:
                    ix.add(i)
                    break
                assert d.contact[i]==b.contact[i] and d.stimulus[i]==b.stimulus[i]
                assert (min(d.left[i],d.right[i])>=2)==(min(b.left[i],b.right[i])>=2)
    assert ix==set(z.index[z.first_split])
    rows = []
    for tag,q,r in [("base",b,x),("restricted",d,a)]:
        terms,_ = gj.diagnostic(q,r)
        orient = np.where(b.chosen==b.sugar,1,-1)
        z[tag+"_oriented"] = terms.margin*orient
        z[tag+"_candidate"] = terms.leader*orient
        z[tag+"_kc_term"] = z[tag+"_kc"]*np.where(b.chosen==b["first"],-1,1)
        z[tag+"_others"] = z[tag+"_oriented"]-z[tag+"_candidate"]-z[tag+"_kc_term"]
    for h in range(8):
        idx = sorted(i for i in ix if d.history[i]==h)
        if not idx:
            continue
        episode = d.episode[idx].min()
        tied = [i for i in idx if d.episode[i]==episode]
        for q in [b,d]:
            assert (q.loc[tied,["first_score","second_score","seed","first"]].nunique()==1).all()
        for i in idx:
            v = z.iloc[i]
            assert v.base_oriented>0 and v.restricted_oriented<=0
            delta = [v["base_"+key]-v["restricted_"+key] for key in ["candidate","kc_term","others"]]
            np.testing.assert_allclose(sum(delta),v.base_oriented-v.restricted_oriented,atol=1e-7,rtol=0)
            rows.append([i,h,d.initial[i],d.episode[i],d.arm[i],d.seed[i],i==tied[0],
                         (x["traces"][i]!=a["traces"][i]).sum(),v.base_oriented,v.restricted_oriented,
                         *delta,*[v.restricted_oriented+c for c in delta]])
    r = pd.DataFrame(rows,columns="trial history initial episode arm seed earliest trace_changes base frozen leader_delta kc_delta others_delta leader kc others".split())
    main = r[r.earliest]
    stats = []
    for col in ["leader","kc","others"]:
        wins = [(main.loc[main.initial==j,col]>0).sum() for j in [0,1]]
        stats.append([col,*wins,sum(wins),sum(wins)>=6 and min(wins)>=3])
    return r,pd.DataFrame(stats,columns="term initial0 initial1 restored passed".split())


if __name__=="__main__":
    r,s = audit()
    print(r.to_string(index=False))
    print(s.to_string(index=False))
    r.to_csv("docs/49zzgl-events.csv",index=False)
    s.to_csv("docs/49zzgl-summary.csv",index=False)
