"""A26. Cross-history body trim and frozen feedback."""
import sys
import pandas as pd
import numpy as np
from trim import trims
import physical
from validation import validate,FeedbackCalibration


def audit(data):
    a = physical.audit(data,trims(),FeedbackCalibration)
    a["absolute_ratio"] = a.absolute_turns/a.groupby("name").absolute_turns.transform("first")
    a["passed"] &= a.absolute_ratio<=.8
    rows = []
    _,w = validate()
    from fresh import schedule
    for name,value in trims().items():
        for seed,d in w.groupby("seed"):
            for kind in ["strong","weak"]:
                epochs = {s:d.iloc[i:j] for i,j,k,s in schedule(seed) if k==kind}
                l,r = epochs[1],epochs[-1]
                x,y = [np.clip(z.adjusted+value,-1,1) for z in [l,r]]
                contrast = l.raw.sum()-r.raw.sum()
                ratio = (x.sum()-y.sum())/contrast if contrast else np.nan
                rows.append([name,seed,kind,x.sum(),y.sum(),ratio,x[l.walking].sum(),y[r.walking].sum(),
                             x.sum()>0 and y.sum()<0 and ratio>=.9])
    return a,pd.DataFrame(rows,columns="history seed kind left right contrast_ratio walking_l walking_r passed".split())


if __name__=="__main__":
    arg = sys.argv[1]
    if arg in physical.NAMES:
        physical.simulate(arg,physical.trace(arg,trims()[arg],FeedbackCalibration),{"feedback":1})
    else:
        data = {n:pd.read_csv(f"results/phase2_{n}_feedback.csv",float_precision="round_trip").to_numpy() for n in physical.NAMES}
        for k,d in zip(["summary","sensory"],audit(data)):
            print(d.round(3).to_string(index=False))
            d.to_csv(f"docs/phase2-a26-{k}.csv",index=False)
        np.savez_compressed("docs/phase2-a26.npz",**data)
