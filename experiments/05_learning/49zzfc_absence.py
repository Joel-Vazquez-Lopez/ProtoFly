"""Reproduce the untouched omission arms and apply frozen contact scores."""
from pathlib import Path
from importlib import import_module

import numpy as np
import pandas as pd


def simulate(brain,roots,edges,trial,outcome,two):
    from brian2 import ms
    tag = "cs" if two else "co"
    rows = pd.read_csv(f"docs/49zz{tag}-results.csv",float_precision="round_trip")
    edges.use_reference = True
    for h in range(8):
        dest = Path(f"results/exp49zzfc_{tag}_{h}.npz")
        if dest.exists():
            continue
        group = rows[rows.history==h]
        fork = group[group.offset==0]
        assert set(fork.arm)=={"move","omit","stay"} and len(fork)==3
        assert (fork[["seed","layout","first","contact","chosen"]].nunique()==1).all()
        row, = fork[fork.arm=="omit"].itertuples()
        assert row.stimulus==row.drive==row.off_drive==0
        with np.load(f"results/exp49zz{tag}_{h}.npz") as r:
            t = group.index.get_loc(row.Index)
            edges.trace = r["traces"][t].copy()
            edges.log.clear()
            edges.whole.clear()
            chosen,vector,scores,obs,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            p = r["paths"]
            for other in fork.itertuples():
                j = group.index.get_loc(other.Index)
                np.testing.assert_array_equal(edges.trace,r["traces"][j])
                np.testing.assert_array_equal(obs,r["obs"][j])
                np.testing.assert_allclose(scores,[other.first_score,other.second_score],rtol=0,atol=1e-7)
                np.testing.assert_allclose(path,p[p[:,0]==other.Index,2:],rtol=0,atol=1e-7)
                assert chosen==other.chosen
        start = len(brain.mon.i)
        end = float(brain.net.t/ms)
        result = outcome(pose,goals,vector,row.sugar,True)
        np.testing.assert_array_equal(result,[row.contact,row.mn9,row.left,row.right,0,0,0])
        cells = np.asarray(brain.mon.i[start:]).copy()
        ticks = np.rint((np.asarray(brain.mon.t[start:]/ms)-end)*10).astype(int)
        assert len(cells)==len(ticks) and ticks.min()>=0 and ticks.max()<10000
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,cells=cells,ticks=ticks)
        tmp.replace(dest)
        print(tag,h,"verified",flush=True)


def collect():
    fb = import_module("49zzfb_single")
    transform = fb.features()
    with np.load("results/exp49j.npz") as f:
        ids = np.searchsorted(f["roots"],fb.er.eq.ep.CB)
    samples,cb = [],[]
    for tag in ["co","cs"]:
        for h in range(8):
            with np.load(f"results/exp49zzfc_{tag}_{h}.npz") as r:
                c,t = r["cells"],r["ticks"]
                samples.append(transform(c,t))
                cb.append([(c[t>=1000]==j).sum() for j in ids])
    full = [np.vstack([x,np.stack(y)]) for x,y in zip(fb.collect(),zip(*samples))]
    return dict(matrix=fb.grams(full),cb=np.array(cb))


def audit(matrix,cb):
    fb = import_module("49zzfb_single")
    assert matrix.shape==(6,80,80) and cb.shape==(16,2)
    with np.load("docs/49zzfb-replay.npz") as f:
        np.testing.assert_array_equal(matrix[:,:64,:64],f["matrix"])
    _,s = fb.audit(matrix[:,:64,:64])
    rows = []
    for k,tag in enumerate(["co","cs"]):
        ref = pd.read_csv(f"docs/49zz{tag}-results.csv")
        omitted = ref[(ref.offset==0)&(ref.arm=="omit")].sort_values("history")
        np.testing.assert_array_equal(cb[8*k:8*k+8],omitted[["left","right"]].to_numpy())
        for j,key in enumerate(fb.NAMES):
            raw = matrix[j,64+k*8:72+k*8,:32]@(np.tile([1.,-1.],16)/16)
            margin = raw-s.center.iloc[j]
            ok = margin<0
            valid = ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3
            rows.append([key,tag,*margin,ok.sum(),ok[::2].sum(),ok[1::2].sum(),valid,valid and s.passed.iloc[j]])
    return pd.DataFrame(rows,columns=["group","tag",*map(str,range(8)),"correct","even","odd","absence","combined"])


if __name__=="__main__":
    data = collect()
    d = audit(**data)
    print(d[["group","tag","correct","even","odd","absence","combined"]].to_string(index=False))
    print("detector false positives",sum(data["cb"].min(1)>=2))
    d.to_csv("docs/49zzfc-scores.csv",index=False)
    np.savez_compressed("docs/49zzfc-replay.npz",**data)
