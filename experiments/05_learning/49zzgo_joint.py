"""Joint freeze of the two right MBON07 targets on matched histories."""
from importlib import import_module

import numpy as np
import pandas as pd

gm = import_module("49zzgm_peer")
paired = gm.paired


def audit():
    z,t,g = paired.compare("go","gj",independent=True)
    b,_,x = paired.data("gj")
    d,_,a = paired.data("go")
    second = d.episode==2
    np.testing.assert_array_equal(x["traces"][second],a["traces"][second])
    live = gm.live
    ids = live.selected(False,True,True)
    np.testing.assert_array_equal(np.sort(ids),np.intersect1d(live.selected(False,True),live.selected(False,False,True)))
    assert pd.read_csv("docs/49zzfy-plastic.csv").mbon.isin(ids).sum()==9433
    def totals(v):
        assert len(v)==32 and not v.duplicated(["history","offset"]).any()
        return v[v.offset>=2].groupby("history").joint.sum().reindex(range(8))
    by = pd.DataFrame(dict(joint=totals(t)))
    late = z.offset>=2
    valid = g["perfect_taste"] and g["upright"] and (d.chosen==d.contact).all() and (d.contact>=0).all()
    z["first_split"] = False
    for _,q in z.groupby("history"):
        for arm in ["move","omit","stay"]:
            branch = q[q.arm.isin(["prefix",arm])]
            for i in branch.index:
                if z.choice_change[i]:
                    z.loc[i,"first_split"] = True
                    break
                assert d.contact[i]==b.contact[i] and d.stimulus[i]==b.stimulus[i]
    rows = []
    for name,tag in [("leader","gk"),("peer","gm")]:
        prior = pd.read_csv(f"docs/49zz{tag}-results.csv")
        keys = ["seed","history","episode","arm","offset","initial","sugar"]
        pd.testing.assert_frame_equal(d[keys],prior[keys])
        z[name+"_miss"] = ~prior.correct
        by[name] = totals(pd.read_csv(f"docs/49zz{tag}-triples.csv"))
        diff = (by[name]-by.joint).to_numpy()
        p = gm.sign_test(diff)
        rows.append([name,by[name].sum(),by.joint.sum(),diff.sum(),(diff>0).sum(),(diff<0).sum(),p,
                     valid and diff.sum()>=2 and (diff>0).sum()>=2,p<=.025])
    s = pd.DataFrame(rows,columns="single original joint loss worse better p descriptive significant".split())
    z["new_error"] = z.miss&~z.leader_miss&~z.peer_miss
    assert b.loc[late,"correct"].all()
    by["interaction"] = by.leader+by.peer-by.joint-2
    s["supported"] = s.descriptive.all() and s.significant.all()
    s["intact"] = valid
    s["retention"] = g["retention"]
    return z,t,by.reset_index(),s


if __name__=="__main__":
    paired.co.report(two=True,restricted=True,independent=True,freeze_leader=True,freeze_peer=True)
    z,t,h,s = audit()
    print(h.to_string(index=False))
    print(s.to_string(index=False))
    print(z[z.first_split].iloc[:,:10].to_string(index=False))
    print("new late errors",z.loc[z.offset>=2,"new_error"].sum())
    for label,q in [("comparison",z),("histories",h),("summary",s)]:
        q.to_csv("docs/49zzgo-"+label+".csv",index=False)
