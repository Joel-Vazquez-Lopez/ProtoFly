"""One-step decisions after matched classes of reward absence."""
from importlib import import_module
import numpy as np
import pandas as pd

cj = import_module("49zzcj_second")


def evaluate():
    records = []
    for tag in ["ch","ci","cj"]:
        stem = "docs/49zz"+tag
        d = pd.read_csv(stem+"-results.csv",float_precision="round_trip")
        p = pd.read_csv(stem+"-paths.csv",float_precision="round_trip")
        with np.load(stem+"-replay.npz") as f:
            a = dict(f)
        if tag=="cj":
            assert all(cj.audit(d,p,a)[1].values())
        else:
            ch = cj.ci.ch
            ch.bw.audit_contacts(d)
            ch.bw.paired.audit(d,p,a,ch.load if tag=="ch" else cj.ci.load,ch.reconstruct)
            d = d[d.policy==1]
        for h,g in d.groupby("history"):
            for event in (["move"] if tag=="cj" else ["move","omission"]):
                move = event=="move"
                pair = g[(g.arm=="move")&g.offset.isin([0,1])] if move else g[(g.arm=="prefix")&g.episode.isin([5,6])]
                first,nxt = list(pair.itertuples())
                old = first.sugar^int(move)
                assert first.sugar==nxt.sugar and nxt.episode==first.episode+1
                eligible = first.contact==old and min(first.left,first.right)<=0
                if eligible:
                    assert first.stimulus==(2 if move else 0)
                records.append([tag,h,first.initial,event,first.contact,old,eligible,nxt.sugar,nxt.chosen,
                                nxt.chosen==nxt.sugar,first.contact==nxt.sugar,1-first.contact==nxt.sugar])
    d = pd.DataFrame(records,columns="tag history initial event contact old eligible target chosen actual repeat switch".split())
    assert len(d)==40
    return d


if __name__=="__main__":
    d = evaluate()
    d.to_csv("docs/49zzcm-events.csv",index=False)
    print(d[~d.eligible])
    for tag,g in d[d.eligible].groupby("tag"):
        print(tag,g.groupby(["event","initial"])[["eligible","actual","repeat","switch"]].sum())
        counts = pd.crosstab(g.contact,g.target)
        print(counts,counts.max(axis=1).sum())
