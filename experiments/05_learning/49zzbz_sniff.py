"""49zzbz. Side-symmetric sampling with fixed pre-contact memory."""
from pathlib import Path
import numpy as np
import pandas as pd


def records():
    d = pd.read_csv("docs/49zzbw-results.csv",float_precision="round_trip")
    d = d[(d.policy==1)&(d.episode.between(2,6)|(d.offset>=2))]
    assert len(d)==72
    return d


def simulate(histories,edges,trial,sides,common):
    d = records()
    with np.load("docs/49zzbw-replay.npz") as a:
        traces = a["traces"]
        np.testing.assert_allclose(a["diag"][d.index,:,1:]@edges.beta,d[["first_score","second_score"]],
                                   atol=1e-7,rtol=0)
    sizes = np.array([[(side==label).sum() for label in ["left","right"]] for side in [*sides,common]])
    assert sizes.sum()==sum(map(len,[*sides,common]))
    print("counts",sizes,flush=True)
    for h in histories:
        dest = Path(f"results/exp49zzbz_{h}.npz")
        if dest.exists():
            continue
        diags,obs,idx = [],[],[]
        for row in d[d.history==h].itertuples():
            edges.trace = traces[row.Index].copy()
            edges.log.clear()
            edges.whole.clear()
            x,z,scores = trial(row.seed,row.layout,row.first,observe_only=True)
            np.testing.assert_array_equal(edges.trace,traces[row.Index])
            np.testing.assert_allclose(z[:,1:]@edges.beta,scores,atol=1e-7,rtol=0)
            diags.append(z)
            obs.append(x)
            idx.append(row.Index)
            print(h,row.Index,"verified",flush=True)
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,diag=diags,obs=obs,idx=idx,sizes=sizes)
        tmp.replace(dest)


def summary(d):
    rows = []
    for k in ["correct","probe"]:
        early = d[d.episode.between(2,6)]
        ret = d[d.episode==6].groupby("initial")[k].sum()
        late = d[d.offset>=2].groupby(["initial","history","offset"])[k].all()
        counts = np.r_[early.groupby("sugar")[k].sum(),ret,late.groupby(level=0).sum()]
        right = early[(early.sugar==0)&(early.target_side==1)][k].sum()
        minimum = late.groupby(level=1).sum().min()
        if k=="correct":
            prior,baseline = counts,right
        passed = (np.all(counts>=[17,17,3,3,6,6]) and np.all(counts>=prior)
                  and minimum>=1 and right>baseline)
        rows.append([k,*counts,right,minimum,passed])
    return pd.DataFrame(rows,columns="model early0 early1 return0 return1 late0 late1 right0 minimum passed".split())


def report():
    d = records().copy()
    bank = []
    for h in range(8):
        with np.load(f"results/exp49zzbz_{h}.npz") as r:
            if not h:
                sizes = r["sizes"]
            np.testing.assert_array_equal(sizes,r["sizes"])
            np.testing.assert_array_equal(d[d.history==h].index,r["idx"])
            bank.append((r["idx"],r["diag"],r["obs"]))
    idx,diag,obs = map(np.concatenate,zip(*bank))
    np.testing.assert_array_equal(idx,d.index)
    m = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = m.beta.where(m.side=="right",0).to_numpy()
    scores = diag[:,:,1:]@beta
    d["first_probe"],d["second_probe"] = scores.T
    d["margin"] = (d.first_score-d.second_score)*(1-2*d.target_order)
    d["probe_margin"] = (d.first_probe-d.second_probe)*(1-2*d.target_order)
    d["probe"] = d.probe_margin>0
    d["phase"] = np.where(d.offset>=2,"late","early")
    d["affected"] = (d.history==1)&(d.arm=="move")&(d.offset>=2)
    s = summary(d)
    print(s.to_string(index=False))
    print(d.groupby(["phase","sugar","target_side","target_order"])[["correct","probe"]].sum())
    print(d.groupby(["phase","sugar","target_side"])[["margin","probe_margin"]].mean())
    print(d[d.affected][["margin","probe_margin"]])
    print("ties",sum(d.probe_margin==0))
    print("sizes",sizes)
    d.drop(columns="seed").to_csv("docs/49zzbz-results.csv",index=True,index_label="trial")
    s.to_csv("docs/49zzbz-summary.csv",index=False)
    np.savez_compressed("docs/49zzbz-replay.npz",idx=idx,diag=diag,obs=obs,sizes=sizes)


if __name__=="__main__":
    report()
