"""Complementary 18-target live control against both matched references."""
from importlib import import_module

import numpy as np
import pandas as pd

live = import_module("49zzgg_live")
paired = import_module("49zzgg_compare")


def audit():
    pair,other = live.selected(),live.selected(True)
    assert len(pair)==12 and len(other)==18 and not np.intersect1d(pair,other).size
    edges = pd.read_csv("docs/49zzfy-plastic.csv")
    assert edges.mbon.isin(other).sum()==4747
    assert edges.mbon.isin(np.r_[pair,other]).all()
    z,t,g = paired.compare("gh")
    q,_,_ = paired.compare("gh","gg")
    for col in ["choice_change","contact_change","kc_changed","mbon_changed","base_kc","base_mbon","base_margin"]:
        z["gg_"+col] = q[col]
    return z,t,g


if __name__=="__main__":
    live.co.report(two=True,restricted=True,complement=True)
    z,t,g = audit()
    print(g)
    print(z[["choice_change","contact_change","taste_error","miss","gg_choice_change","gg_contact_change"]].sum())
    for key in ["kc_changed","mbon_changed","choice_change","contact_change","taste_error"]:
        print(key,z[z[key]>0].head(1).to_string(index=False))
    z.to_csv("docs/49zzgh-comparison.csv",index=False)
