"""Matched peer freeze and exact sign comparison by history."""
from importlib import import_module

import numpy as np
import pandas as pd

paired = import_module("49zzgg_compare")
live = import_module("49zzgg_live")


def sign_test(diff):
    assert diff.shape==(8,)
    flips = 1-2*((np.arange(256)[:,None]>>np.arange(8))&1)
    null = flips@diff
    return (np.abs(null)>=abs(diff.sum())).mean()


def audit():
    z,t,g = paired.compare("gm","gj",independent=True)
    b,_,x = paired.data("gj")
    d,_,a = paired.data("gm")
    second = d.episode==2
    np.testing.assert_array_equal(x["traces"][second],a["traces"][second])
    prev = pd.read_csv("docs/49zzgk-comparison.csv")
    pd.testing.assert_frame_equal(z.iloc[:,:6],prev.iloc[:,:6])
    old = pd.read_csv("docs/49zzgk-triples.csv")
    z["first_split"] = False
    for _,q in z.groupby("history"):
        pre = q[q.arm=="prefix"]
        for arm in ["move","omit","stay"]:
            branch = pd.concat([pre,q[q.arm==arm]])
            hit = branch[branch.choice_change]
            if len(hit):
                z.loc[hit.index[0],"first_split"] = True
    z["previous_split"] = prev.first_split
    z["previous_miss"] = prev.miss
    def totals(v):
        return v[v.offset>=2].groupby("history").joint.sum().reindex(range(8))
    by = pd.DataFrame(dict(leader=totals(old),peer=totals(t))).reset_index()
    by["difference"] = by.peer-by.leader
    diff = by.difference.to_numpy()
    late = z.offset>=2
    acq = d.episode.between(2,4)
    assert b.loc[acq,"correct"].all() and b.loc[late,"correct"].all()
    loss = z[acq&z.miss]
    valid = g["perfect_taste"] and g["upright"] and (d.chosen==d.contact).all() and (d.contact>=0).all()
    effect = valid and (loss.history.nunique()>=2 or (by.peer<2).sum()>=2)
    descriptive = diff.sum()>=2 and (diff>0).sum()>=3 and (diff<0).sum()<=1
    p = sign_test(diff)
    s = dict(acq_loss=len(loss),acq_histories=loss.history.nunique(),late_errors=z.loc[late,"miss"].sum(),
             overlap=(late&z.miss&z.previous_miss).sum(),splits=z.first_split.sum(),
             common_splits=(z.first_split&z.previous_split).sum(),changed=z.choice_change.sum(),
             peer=by.peer.sum(),leader=by.leader.sum(),wins=(diff>0).sum(),losses=(diff<0).sum(),
             p=p,descriptive=descriptive,supported=descriptive and p<=.05,
             intact=valid,contribution=effect,retention=g["retention"])
    return z,t,by,pd.DataFrame([s])


if __name__=="__main__":
    paired.co.report(two=True,restricted=True,independent=True,freeze_peer=True)
    z,t,h,s = audit()
    print(h.to_string(index=False))
    print(s.to_string(index=False))
    print(z[z.first_split].iloc[:,:10].to_string(index=False))
    for label,q in [("comparison",z),("histories",h),("summary",s)]:
        q.to_csv("docs/49zzgm-"+label+".csv",index=False)
