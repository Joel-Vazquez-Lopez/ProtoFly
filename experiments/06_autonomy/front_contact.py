"""A99. Within-turn contrasts by tarsal contact before the first pulse tick."""
import numpy as np
import pandas as pd
from front_pulse import BASE as REF

BASE = "docs/phase2-a99-"


def analyze():
    turns = pd.read_csv(REF+"turns.csv")
    feet = pd.read_csv(REF+"contacts.csv")
    d = turns[turns.exposed].merge(feet[feet.manipulated],on=["seed","epoch","arm"],validate="one_to_one")
    assert (d.foot==d.leg).all()
    d["effect"] = d.delta.abs()
    d["early"] = d.delta50.abs()
    d["force"] = d.force_abs
    index = ["seed","epoch","side"]
    g = d.groupby(index+["leg"])
    assert (g.size()==2).all() and (g.grounded.nunique()==1).all()
    p = g[["grounded","effect","early","force"]].mean().unstack()
    p.columns = [f"{leg}_{field}" for field,leg in p.columns]
    p = p.reset_index()
    p["state"] = np.select([(p.lf_grounded+p.rf_grounded)==2,p.lf_grounded==1,p.rf_grounded==1],
                           ["both","left","right"],default="neither")
    direction = p.rf_grounded-p.lf_grounded
    for k in ["effect","early","force"]:
        p[k+"_gap"] = (p["rf_"+k]-p["lf_"+k])*direction.replace(0,np.nan)
    p["agreement"] = np.sign(p.rf_effect-p.lf_effect)*np.sign(p.rf_force-p.lf_force)
    counts = p.groupby("state").agg(turns=("seed","size"),left_cue=("side",lambda x:(x==1).sum()),
            right_cue=("side",lambda x:(x==-1).sum()),left_effect=("lf_effect","median"),
            right_effect=("rf_effect","median"),left_early=("lf_early","median"),
            right_early=("rf_early","median"),left_force=("lf_force","median"),right_force=("rf_force","median"),
            agreement=("agreement",lambda x:(x==1).sum()),ties=("agreement",lambda x:(x==0).sum()))
    unique = p[direction!=0]
    med = unique.groupby("seed")[["effect_gap","early_gap","force_gap"]].median()
    rows = []
    for name,s in [("grounded",1),("airborne",-1)]:
        cases = unique.state.value_counts()
        checks = [("turns",len(unique),30),("left_only",cases.get("left",0),10),("right_only",cases.get("right",0),10),
                  ("histories",len(med),10),("endpoint",s*unique.effect_gap.median(),.005),
                  ("consistent",(s*med.effect_gap>0).mean(),.75),
                  ("orientations",(s*unique.groupby("state").effect_gap.median()>0).sum(),2),
                  ("cue_sides",(s*unique.groupby("side").effect_gap.median()>0).sum(),2),
                  ("force",s*unique.force_gap.median(),0)]
        rows.extend([name,k,v,t,v>t if k=="force" else v>=t] for k,v,t in checks)
    return dict(pairs=p,states=counts.reset_index(),histories=med.reset_index(),
                gates=pd.DataFrame(rows,columns="advantage criterion observed threshold passed".split()))


if __name__=="__main__":
    frames = analyze()
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv",index=False)
    print(frames["states"].to_string(index=False))
    print(frames["gates"].to_string(index=False))
    print(frames["pairs"][["effect_gap","early_gap","force_gap"]].median())
