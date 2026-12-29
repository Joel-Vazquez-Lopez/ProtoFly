"""Pair-only live reversals compared with both the baseline and its complement."""
from importlib import import_module

import numpy as np
import pandas as pd

gm = import_module("49zzgm_peer")
paired = gm.paired


def audit():
    z,t,g = paired.compare("gt","gj",independent=True)
    b,_,x = paired.data("gj")
    d,_,a = paired.data("gt")
    second = d.episode==2
    np.testing.assert_array_equal(x["traces"][second],a["traces"][second])
    live = gm.live
    ids = live.selected(pair_live=True)
    np.testing.assert_array_equal(np.sort(ids),np.setdiff1d(live.selected(),live.selected(False,True,True)))
    assert pd.read_csv("docs/49zzfy-plastic.csv").mbon.isin(ids).sum()==1355
    z["first_split"] = False
    for _,q in z.groupby("history"):
        for arm in ["move","omit","stay"]:
            for i in q.index[q.arm.isin(["prefix",arm])]:
                if z.choice_change[i]:
                    z.loc[i,"first_split"] = True
                    break
                assert d.contact[i]==b.contact[i] and d.stimulus[i]==b.stimulus[i]
    other = pd.read_csv("docs/49zzgo-triples.csv")
    keys = ["initial","history","offset"]
    pd.testing.assert_frame_equal(t[keys],other[keys])
    def totals(v):
        return v[v.offset>=2].groupby("history").joint.sum().reindex(range(8))
    h = pd.DataFrame(dict(pair=totals(t),ten=totals(other))).reset_index()
    h["difference"] = h.pair-h.ten
    p = gm.sign_test(h.difference.to_numpy())
    retention = g.pop("retention")
    g["reached"] = (d.contact==d.chosen).all()
    g["behavior"] = all(g.values())
    g["retention"] = retention and g["reached"]
    g["p"] = p
    g["superior"] = p<=.05 and h.difference.sum()>0
    return z,t,h,pd.DataFrame([g])


if __name__=="__main__":
    paired.co.report(two=True,restricted=True,independent=True,pair_live=True)
    z,t,h,s = audit()
    print(h.to_string(index=False))
    print(s.to_string(index=False))
    print(z[z.first_split].iloc[:,:10].to_string(index=False))
    print("choice changes",z.choice_change.sum(),"correct",(~z.miss).sum())
    for name,q in [("comparison",z),("histories",h),("gates",s)]:
        q.to_csv("docs/49zzgt-"+name+".csv",index=False)
