"""Matched live frozen weights versus removal of a fixed score term."""
from importlib import import_module

import numpy as np
import pandas as pd

gj = import_module("49zzgj_fresh")
paired = gj.paired


def audit():
    z,t,g = paired.compare("gk","gj",independent=True)
    b,_,x = paired.data("gj")
    d,_,a = paired.data("gk")
    second = d.episode==2
    np.testing.assert_array_equal(x["traces"][second],a["traces"][second])
    ref,_ = gj.diagnostic(b,x)
    alt,_ = gj.diagnostic(d,a)
    z["base_leader"] = ref.leader
    z["live_leader"] = alt.leader
    z["drop_error"] = ~ref.without_ok
    z["live_loss"] = b.correct&~d.correct
    z["live_gain"] = ~b.correct&d.correct
    z["first_split"] = False
    for _,q in z.groupby("history"):
        pre = q[q.arm=="prefix"]
        for arm in ["move","omit","stay"]:
            branch = pd.concat([pre,q[q.arm==arm]])
            hit = branch[branch.choice_change]
            if len(hit):
                z.loc[hit.index[0],"first_split"] = True
    late = z.offset>=2
    acq = d.episode.between(2,4)
    joint = t[t.offset>=2]
    base = pd.read_csv("docs/49zzgj-triples.csv").query("offset>=2")
    assert base.joint.all() and b.loc[acq,"correct"].all()
    loss = z[acq&z.live_loss]
    failed = joint[~joint.joint]
    valid = g["perfect_taste"] and g["upright"] and (d.chosen==d.contact).all() and (d.contact>=0).all()
    effect = valid and (loss.history.nunique()>=2 or failed.history.nunique()>=2)
    s = dict(acq_loss=len(loss),acq_histories=loss.history.nunique(),joint_loss=len(failed),
             joint_histories=failed.history.nunique(),live_late_errors=z.loc[late,"miss"].sum(),
             predicted=z.loc[late,"drop_error"].sum(),overlap=(late&z.miss&z.drop_error).sum(),
             changed=z.choice_change.sum(),gained=z.live_gain.sum(),lost=z.live_loss.sum(),
             intact=valid,contribution=effect,retention=g["retention"])
    return z,t,pd.DataFrame([s])


if __name__=="__main__":
    gj.co.report(two=True,restricted=True,independent=True,freeze_leader=True)
    z,t,s = audit()
    print(s.to_string(index=False))
    print(z[z.first_split].iloc[:,:10].to_string(index=False))
    z.to_csv("docs/49zzgk-comparison.csv",index=False)
    s.to_csv("docs/49zzgk-summary.csv",index=False)
