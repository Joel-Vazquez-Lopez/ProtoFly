"""49zzcf. Cross-score both policies on both banks of pre-choice observations."""
from importlib import import_module

import numpy as np
import pandas as pd


def evaluate():
    ce = import_module("49zzce_control")
    d = pd.read_csv("docs/49zzce-results.csv",float_precision="round_trip")
    paths = pd.read_csv("docs/49zzce-paths.csv",float_precision="round_trip")
    ce.bw.audit_contacts(d)
    with np.load("docs/49zzce-replay.npz") as r:
        a = dict(r)
    ce.bw.paired.audit(d,paths,a,ce.load,ce.reconstruct)
    m = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    spike = a["diag"][:,:,1:]@m.beta.where(m.side=="right",0).to_numpy()
    eff = ce.reconstruct(d.assign(policy=1),a,spike.copy())
    key = ["history","episode","arm"]
    x,y = (d[d.policy==i] for i in [0,1])
    np.testing.assert_array_equal(x[key],y[key])
    assert np.array_equal(d.policy,np.arange(len(d))%2)
    d["same_after"] = np.repeat((a["final"][::2]==a["final"][1::2]).all(1),2)
    for name,scores in [("spike",spike),("eff",eff)]:
        d[name] = scores.argmax(axis=1)==d.target_order
        d[name+"_margin"] = (scores[:,0]-scores[:,1])*(1-2*d.target_order)
    np.testing.assert_array_equal(np.where(d.policy==0,d.spike,d.eff),d.correct)
    d["phase"] = np.select([d.episode==1,d.episode.between(2,4),d.episode==5,d.episode==6,
                            d.offset<0,d.offset==0,d.offset==1],["initial","acquisition","omission",
                            "return","prefix7","fork","plus1"],default="late")
    d["scored"] = d.episode.between(2,6)|(d.offset>=2)
    d["gain"] = ~d.spike&d.eff
    d["cost"] = d.spike&~d.eff
    return d[key+["policy","initial","offset","sugar","target_order","target_side","shared","same_after",
                  "phase","scored","spike","eff","spike_margin","eff_margin","gain","cost"]]


if __name__=="__main__":
    d = evaluate()
    print(d.groupby(["policy","phase"])[["shared","spike","eff","gain","cost"]].sum())
    print(d[d.scored].groupby(["policy","sugar"])[["shared","spike","eff","gain","cost"]].sum())
    print(d[(d.policy==0)&d.scored&~d.spike].to_string(index=False))
    print(d[(d.policy==0)&(d.spike!=d.eff)].drop_duplicates("history").to_string(index=False))
    print("shared",d.shared.sum()/2,"same updates",d.same_after.sum()/2)
    d.to_csv("docs/49zzcf-cross.csv",index=False)
