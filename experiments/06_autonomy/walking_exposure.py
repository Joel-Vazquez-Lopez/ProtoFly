"""A101. Audit command-state composition and matched yaw cancellation."""
import pandas as pd
import numpy as np

BASE = "docs/phase2-a101-"


def analyze(d):
    d = d.copy()
    d["time_share"] = d.walking_ms/d.ms
    d["impulse_share"] = d.walking_gross/d.all_gross
    recombined = 0
    for state,ms in [("walking",d.walking_ms),("stopped",d.ms-d.walking_ms)]:
        gross = d[state+"_gross"]
        cancel = d[state+"_cancellation"]
        assert cancel.isna().equals(gross.eq(0))
        recombined += gross*cancel.fillna(0)
        d[state] = cancel.where((ms>=100)&(gross>0))
    error = abs(recombined/d.all_gross-d.all_cancellation).max()
    assert error <= 1e-10
    print("Maximum recombination error",error)
    rows,history = [],[]
    for metric,sign,threshold in [("time_share",1,.15),("impulse_share",1,None),
                                  ("walking",-1,.05),("stopped",-1,None)]:
        def gap(g):
            return sign*(g.loc[g.correct,metric].median()-g.loc[~g.correct,metric].median())
        g = d.dropna(subset=[metric])
        left,right = [gap(g[g.side==s]) for s in (1,-1)]
        diff = pd.Series({k:gap(x) for k,x in g.groupby("seed")}).dropna()
        history.extend([metric,k,v] for k,v in diff.items())
        positive = (diff>0).sum()
        passed = threshold is not None and gap(g)>=threshold and min(left,right)>0 and len(diff)>=8 and positive>=.75*len(diff)
        rows.append([metric,g.correct.sum(),(~g.correct).sum(),g[g.correct][metric].median(),
                     g[~g.correct][metric].median(),gap(g),left,right,len(diff),positive,
                     "descriptive" if threshold is None else "pass" if passed else "fail"])
    pairs = []
    for m in d[~d.correct].itertuples():
        choices = d[d.correct & d.side.eq(m.side) & d.seed.eq(m.seed)].copy()
        choices["distance"] = abs(choices.time_share-m.time_share)
        choices["duration"] = abs(choices.ms-m.ms)
        choices = choices[choices.distance<=.10+1e-12].sort_values(["distance","duration","epoch"])
        if choices.empty:
            pairs.append([m.seed,m.side,m.epoch,None,None,None,None])
        else:
            c = choices.iloc[0]
            pairs.append([m.seed,m.side,m.epoch,c.epoch,c.distance,c.duration,m.all_cancellation-c.all_cancellation])
    pairs = pd.DataFrame(pairs,columns="seed side miss matched time_gap duration_gap_ms excess".split())
    p = pairs.dropna()
    h = p.groupby("seed").excess.median()
    sides = p.groupby("side").excess.median()
    coverage = len(p)>=12 and len(h)>=8 and len(sides)==2
    passed = coverage and p.excess.median()>=.05 and sides.min()>0 and (h>0).mean()>=.75
    match = dict(matches=len(p),reuses=p.duplicated(["seed","matched"]).sum(),histories=len(h),
                 positive=(h>0).sum(),median=p.excess.median(),left=sides.get(1),right=sides.get(-1),
                 result="inconclusive" if not coverage else "pass" if passed else "fail")
    return dict(pairs=pairs,matching=pd.DataFrame([match]),
                histories=pd.DataFrame(history,columns=["metric","seed","gap"]),
                gaps=pd.DataFrame(rows,columns="metric n_correct n_miss correct miss gap left right histories positive result".split()))


if __name__=="__main__":
    for key,frame in analyze(pd.read_csv("docs/phase2-a100-turns.csv")).items():
        frame.to_csv(BASE+key+".csv",index=False)
        if key in ("gaps","matching"):
            print(frame.to_string(index=False))
