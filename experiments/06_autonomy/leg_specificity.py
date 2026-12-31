"""A97. Matched comparisons of right-front divergence within a history."""
import numpy as np
import pandas as pd
from leg_context import BASE, REF
from noisy import schedule

OUT = "docs/phase2-a97-"


def inputs():
    d = pd.read_csv(BASE+"legs.csv")
    p = d.pivot(index=["seed","epoch","request","lag","large"],columns="leg",values="angle")
    rest = np.sqrt((p.drop(columns="rf")**2).mean(axis=1))
    h = p[["rf"]].assign(other=rest).rename_axis(columns=None).reset_index()
    with np.load(REF+"forks.npz") as f:
        h["walking"] = [bool(f[f"{r.seed}_{r.request}_{schedule(r.seed)[r.epoch][0]}_native_sham_control"][0,3])
                        for r in h.itertuples()]
    return h


def match(h,name):
    rows = []
    for (seed,walk),d in h.groupby(["seed","walking"]):
        candidates = []
        for a in d[d.large].itertuples():
            for b in d[~d.large].itertuples():
                if a.epoch==b.epoch:
                    continue
                gap = abs(np.log(max(1e-8,a.other)/max(1e-8,b.other)))
                if gap<=np.log(2):
                    candidates.append((gap,a.epoch,b.epoch,a.request,b.request,a.Index,b.Index))
        used = set()
        for gap,ea,eb,ra,rb,i,j in sorted(candidates):
            if i in used or j in used:
                continue
            used.update([i,j])
            a,b = d.loc[i],d.loc[j]
            rows.append([name,seed,walk,ea,eb,ra,rb,gap,a.other,b.other,a.rf,b.rf,a.rf-b.rf])
    m = pd.DataFrame(rows,columns=("sample seed walking large_epoch small_epoch large_request small_request log_gap "
                                    "large_other small_other large_rf small_rf difference").split())
    med = m.groupby("seed").difference.median()
    passed = (len(m)>=20 and len(med)>=8 and 3*(m.difference>0).sum()>=2*len(m)
              and 4*(med>0).sum()>=3*len(med) and m.difference.median()>0)
    return m,[name,len(h),len(m),h.large.sum()-len(m),(~h.large).sum()-len(m),len(med),
              (m.difference>0).sum(),(med>0).sum(),m.difference.median(),m.large_other.median(),
              m.small_other.median(),np.exp(m.log_gap.median()),passed]


def analyze():
    h = inputs()
    u = h.sort_values(["lag","request"]).drop_duplicates(["seed","epoch"])
    pairs,stats = zip(match(u,"unique"),match(h,"all"))
    return dict(inputs=h,matches=pd.concat(pairs,ignore_index=True),
                summary=pd.DataFrame(stats,columns=("sample observations matches unmatched_large unmatched_small histories "
                    "positive positive_histories median_difference median_large_other median_small_other median_factor passed").split()))


if __name__=="__main__":
    f = analyze()
    for name,d in f.items():
        d.to_csv(OUT+name+".csv",index=False)
    print(f["summary"].to_string(index=False))
