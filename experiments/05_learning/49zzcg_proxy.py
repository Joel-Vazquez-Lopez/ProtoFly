"""49zzcg. Frozen reference-supervised proxy using only spikes at inference."""
from importlib import import_module
import sys
import numpy as np
import pandas as pd

LOCK = "docs/49zzcg-model.csv"
SIDES = "docs/49zzcg-kcs.csv"


def features(obs,counts,side):
    return np.column_stack([counts[:,0].astype(float)-counts[:,1],
                            *[(obs[:,0,side==k].sum(1)-obs[:,1,side==k].sum(1))
                              for k in ["left","right"]]])


def archive(tag,policy,side):
    df = pd.read_csv(f"docs/49zz{tag}-results.csv",float_precision="round_trip")
    with np.load(f"docs/49zz{tag}-replay.npz") as a:
        if "policy" in df:
            df = df[df.policy==policy]
            obs,counts = a["obs"][df.index],a["diag"][df.index,:,1:]
        else:
            obs,counts = a["counts"],a["mbon"]
        traces = a["traces"][df.index]
    assert len(df)==116
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    scores = counts@model.beta.where(model.side=="right",0).to_numpy()
    np.testing.assert_allclose(scores,df[["first_score","second_score"]],atol=1e-7,rtol=0)
    with np.load("docs/49zzcb-weights.npz") as r:
        base = obs*r["matrix"].sum(1)
    factor = import_module("49zz_drive").scale(4*traces)
    ref = 1-(base*factor[:,None,:]).sum(2)/base.sum(2)
    if tag=="ce":
        with np.load("docs/49zzce-replay.npz") as r:
            np.testing.assert_array_equal(traces,r["traces"][1::2])
        control = pd.read_csv("docs/49zzce-results.csv").query("policy==1")
        np.testing.assert_allclose(ref,control[["first_score","second_score"]],atol=1e-7,rtol=0)
    else:
        d = pd.read_csv("docs/49zzcd-decisions.csv")
        np.testing.assert_allclose(ref,d[(d.cohort==tag)&(d.policy==policy)][["first_loss","second_loss"]],
                                   atol=1e-7,rtol=0)
    return df.copy(),features(obs,counts,side),ref[:,0]-ref[:,1]


def fit(side):
    _,xx,yy = zip(*(archive(tag,0,side) for tag in ["w","am","ap"]))
    x,y = np.vstack(xx),np.concatenate(yy)
    assert x.shape==(348,32)
    rms = np.maximum(1,np.sqrt((x*x).mean(0)))
    z = x/rms
    beta = np.linalg.solve(z.T@z+10*np.eye(32),z.T@y)/rms
    names = pd.read_csv("docs/49zzg-cells.csv").root.astype(str).tolist()+["KC_left","KC_right"]
    return pd.DataFrame(dict(feature=names,rms=rms,beta=beta))


def freeze():
    with np.load("results/exp49zy.npz") as r:
        ids = r["ids"]
    side = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                       sep="\t",usecols=["root_id","side"]).set_index("root_id").reindex(ids).fillna("unknown")
    assert len(side)==5068 and side.index.is_unique
    print(side.side.value_counts())
    model = fit(side.side.to_numpy())
    side.to_csv(SIDES,mode="x")
    model.to_csv(LOCK,index=False,mode="x")


def evaluate(tag,policy,beta,side):
    d,x,y = archive(tag,policy,side)
    d["cohort"] = tag
    d["margin"] = (x@beta)*(1-2*d.target_order)
    d["reference"] = y*(1-2*d.target_order)>0
    d["proxy"] = d.margin>0
    early = d.episode.between(2,6)
    late = d.offset>=2
    selected = early|late
    rows = []
    for key in ["correct","proxy"]:
        a = d[early].groupby("sugar")[key].sum()
        b = d[d.episode==6].groupby("initial")[key].sum()
        paired = d[late].groupby(["initial","history","offset"])[key].all()
        c = paired.groupby(level=0).sum()
        minimum = paired.groupby(level=1).sum().min()
        if key=="correct":
            prior,old = a,c.sum()
        passed = (a.min()>=17 and b.min()>=3 and c.min()>=6 and minimum>=1 and
                  (a>=prior).all() and c.sum()>=old+2)
        rows.append([tag,key,*a,*b,*c,minimum,(d.loc[selected,key]==d.loc[selected,"reference"]).sum(),passed])
    print(d[selected].groupby(["sugar","target_side"])[["correct","proxy","reference"]].sum())
    print("ties",sum(d.margin==0))
    return d["cohort history arm episode offset initial sugar target_side target_order correct margin proxy reference".split()],rows


def report():
    beta = pd.read_csv(LOCK,float_precision="round_trip").beta.to_numpy()
    side = pd.read_csv(SIDES).side.to_numpy()
    parts,rows = [],[]
    for tag,policy in [("bw",1),("ce",0)]:
        d,r = evaluate(tag,policy,beta,side)
        parts.append(d)
        rows.extend(r)
    out = pd.DataFrame(rows,columns="cohort model early0 early1 return0 return1 late0 late1 minimum agreement passed".split())
    print(out.to_string(index=False))
    pd.concat(parts).to_csv("docs/49zzcg-decisions.csv",index=False)
    out.to_csv("docs/49zzcg-summary.csv",index=False)


if __name__=="__main__":
    if sys.argv[1:]==["--freeze"]:
        freeze()
    else:
        report()
