"""A45 criteria. Compare the same eight histories under both cue orders."""
import numpy as np
import pandas as pd
from fresh import generate
from matched import groups,SEEDS as ORDERS,TYPES
from recovery_report import bins
from adapt_report import score
from replication import SEEDS

BASE = "docs/phase2-a45-"


def audit(population=None):
    stem = "a45" if population is None else "a46-"+population
    if population=="mixed":
        stem = "a47"
    if population=="depression":
        stem = "a49"
    if population=="bilateral":
        stem = "a51"
    reference = pd.read_csv("docs/phase2-a39-summary.csv").set_index(["seed","gain"])
    cross = pd.read_csv("docs/phase2-a42-summary.csv").set_index("seed")
    rows = []
    for tag in ["a39","a42"]:
        rev = tag=="a42"
        d = pd.concat([score(stem+"-"+tag,(.25,),SEEDS[j:j+2]) for j in range(0,8,2)],ignore_index=True)
        for i,row in d.iterrows():
            seed = row.seed
            g = groups(ORDERS[i%2])
            with np.load(f"docs/phase2-{stem}-{tag}-{seed}-0.25.npz") as f:
                if population=="bilateral":
                    assert f["scope"]==3395 and f["weights"].shape==(140,4)
                elif population=="depression":
                    assert f["scope"]==3395 and len(f["delivered"])==4
                elif population is None:
                    assert f["steering_gain"]==.05 and f["scope"]==3395
                    np.testing.assert_array_equal(f["steering_targets"],[r for k in TYPES for r in g[k][0][0]])
                else:
                    assert f["population"]==population and f["scope"]=={"ALLN":429,"ALPN":685,"mixed":1114}[population]
                    assert len(np.unique(f["selected"]))==f["scope"]
                    if population=="mixed":
                        assert f["projection_gain"]==.20
                        for cls,subset in zip(["ALLN","ALPN"],[slice(429),slice(429,None)]):
                            with np.load(f"docs/phase2-a46-{cls}-{tag}-{seed}-0.25.npz") as ref:
                                np.testing.assert_array_equal(f["selected"][subset],ref["selected"])
                t,r = f["t"],f["root"]
                tick,_ = generate(seed,int(f["n"]),int(f["nl"]),reverse=rev)
                np.testing.assert_array_equal(np.bincount(tick//500,minlength=140),f["applied"])
                assert not f["applied"][80:].any()
            l,h = [bins(t,r,[root]) for root in g["DNa02"][0][0]]
            left_first = bool(seed%2)!=rev
            first,second,weak1,weak2 = [round(np.clip(.4*(l-h)[k:k+10],-1,1).sum(),8) for k in (30,40,60,70)]
            left,right,wl,wr = (first,second,weak2,weak1) if left_first else (second,first,weak1,weak2)
            control = reference.loc[seed,0]
            ratio = ((left-right)/(control.left-control.right)
                     if not rev and control.left>control.right else np.nan)
            ok = row.restart and left>0>right
            strict = (ok and row.post3-control.post3>=10 and not ratio<.75) if not rev else np.nan
            before = cross.loc[seed,"reversed_contrast" if rev else "original_contrast"]
            rows.append([seed,tag,row.air,row.before,row.first_bin,row.post1,row.post2,row.post3,
                         row["ge"],row.be,left,right,wl,wr,left-right,before,ratio,
                         row.air>=12 and row.before==0 and 1<=row.first_bin<=20,ok,strict])
    a = pd.DataFrame(rows,columns=("seed sequence air before first_bin post1 post2 post3 ge be left right "
                                   "weak_l weak_r contrast baseline_contrast ratio resumed ok strict").split())
    original = a[a.sequence=="a39"]
    # Each weak slot has one left-high and one right-high observation across the two sequences.
    original_by_seed = original.set_index("seed")
    reversed_by_seed = a[a.sequence=="a42"].set_index("seed")
    weak_slots = ((original_by_seed.weak_l>0)&(reversed_by_seed.weak_r<0)).sum()
    weak_slots += ((original_by_seed.weak_r<0)&(reversed_by_seed.weak_l>0)).sum()
    metrics = dict(timely=a.resumed.sum(),both_orders=a.groupby("seed").ok.all().sum(),
                   strict_left=original[original.seed%2==1].strict.sum(),
                   strict_right=original[original.seed%2==0].strict.sum(),
                   weak_slots=weak_slots,
                   contrast_retained=a.contrast.sum()/a.baseline_contrast.sum())
    limits = dict(timely=16,both_orders=6,strict_left=3,strict_right=3,weak_slots=8,contrast_retained=.75)
    report = pd.DataFrame({"observed":metrics,"required":limits})
    report["passed"] = report.observed>=report.required
    return a,report.rename_axis("criterion").reset_index()


if __name__=="__main__":
    for key,d in zip(["summary","gates"],audit()):
        print(d.round(3).to_string(index=False))
        d.to_csv(BASE+key+".csv",index=False)
