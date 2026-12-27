"""49zzy. Transfer historical scores to fresh balanced responses."""
from importlib import import_module

import numpy as np
import pandas as pd

paired = import_module("49zzx_paths").paired


def read_activity():
    with np.load("docs/49zzw-replay.npz") as data:
        cells = {root:x for root,x in zip(data["roots"],data["neurons"].transpose(2,0,1))}
        roots = pd.read_csv("docs/49zzb-model.csv").root
        for root,x in zip(roots,data["mbon"].transpose(2,0,1)):
            if root in cells:
                np.testing.assert_array_equal(x,cells[root])
            cells[root] = x
    return cells


def evaluate(df,scores):
    rows = []
    late = df.offset>=2
    for name,x in scores.items():
        margin = (x[:,0]-x[:,1])*(1-2*df.target_order)
        pair_wins = (margin[late]>0).groupby([df.history[late],df.offset[late]]).all().sum()
        for o in (0,1):
            core = df.episode.between(2,6) & (df.sugar==o)
            ix,delta = paired(df,x,o)
            stable = ix.offset>=2
            left,right = [(delta[stable & (ix.side==i)]>0).sum() for i in (0,1)]
            wins = (margin[core]>0).sum()
            signal = left+right >= 12 and min(left,right) >= 5
            rows.append([name,o,delta[stable].mean(),(delta[stable]==0).sum(),left,right,
                         left+right,signal,wins,pair_wins])
    result = pd.DataFrame(rows,columns="group odor mean unchanged left right positive signal core late_pairs".split())
    result["passed"] = (result.signal & (result.core>=17) & (result.late_pairs>=12)).groupby(result.group).transform("all")
    return result


def omit(df,cells):
    dm1 = df[df.episode.between(2,6) & (df.sugar==0) & (df.category=="reader")]
    if dm1.empty:
        print("No qualifying reader error")
        return
    m = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = m.beta.where(m.side=="right",0).to_numpy()
    contributions = np.load("docs/49zzx-attribution.npz")["contributions"]
    j = contributions[dm1.index].mean(0).argmin()
    assert contributions[dm1.index,j].mean() < 0
    candidate = beta.copy()
    candidate[j] = 0
    with np.load("docs/49zzy-training.npz") as a:
        x = a["counts"][...,np.searchsorted(a["roots"],m.root)]
    hist = []
    fresh = []
    for weights in [beta,candidate]:
        s = x @ weights
        margin = (s[:,:,:,0]-s[:,:,::-1,1])*np.array([1,-1])[:,None,None]
        hist.append((margin>0).sum(axis=1))
        obs = np.stack([cells[k] for k in m.root],axis=-1) @ weights
        correct = (obs[:,0]-obs[:,1])*(1-2*df.target_order)>0
        core = df.episode.between(2,6)
        late = df.offset>=2
        fresh.append([*correct[core].groupby(df.sugar[core]).sum().tolist(),correct[df.episode==6].sum(),
                      correct[late].groupby([df.history[late],df.offset[late]]).all().sum()])
    gains = np.subtract(*hist[::-1])
    change = np.subtract(*fresh[::-1])
    passed = gains.min()>=0 and gains[0].sum()>0 and change[0]>=2 and change[1:].min()>=0
    print("omitted",m.root.iloc[j],m.cell_type.iloc[j],"historical",hist,"fresh",fresh,"pass",passed)
    pd.DataFrame([[name,m.root.iloc[j],*h.ravel(),*f] for name,h,f in zip(["full_right","omit"],hist,fresh)],
                 columns="condition tested_root DM1_layout0 DM1_layout1 DM4_layout0 DM4_layout1 DM1 DM4 returns late".split()).to_csv(
                     "docs/49zzy-omission.csv",index=False)


def main():
    df = pd.read_csv("docs/49zzx-decisions.csv")
    cells = read_activity()
    summary = pd.read_csv("docs/49zzx-summary.csv")
    if not summary.loc[summary.family=="motor","passes"].all():
        model = pd.read_csv("docs/49zzy-model.csv",float_precision="round_trip")
        scores = {}
        for name,g in model.groupby("group"):
            x = np.stack([cells[k] for k in g.root],axis=-1)
            scores[name] = (x-g.center.to_numpy()) @ g.beta.to_numpy()
        result = evaluate(df,scores)
        result.to_csv("docs/49zzy-population.csv",index=False)
        print(result.round(4).to_string(index=False))
    omit(df,cells)


if __name__ == "__main__":
    main()
