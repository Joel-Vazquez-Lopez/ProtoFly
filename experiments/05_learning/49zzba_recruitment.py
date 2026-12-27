"""49zzba. Screen unmodified contact input activity across PAM."""
from importlib import import_module

import numpy as np
import pandas as pd

passes = import_module("49zzai_taste").passes
TARGET = 720575940610569028


def summarize(data):
    rows = []
    for root,g in data.groupby("root"):
        assert g.history.tolist()==list(range(8))
        good = [passes(g[k].to_numpy()) for k in ["positive","net","voltage"]]
        good[2] &= g.voltage.mean()>=.1
        rows.append([root,g.cell.iloc[0],g.side.iloc[0],g.sources.iloc[0],g.active_empty.iloc[0],
                     g.active_sugar.iloc[0],g.pos_sugar.iloc[0],g.positive.mean(),g.net.mean(),
                     g.voltage.mean(),*good,all(good),g.empty_spikes.sum(),g.sugar_spikes.sum(),
                     g.gap.min(),g.gap.min()<=1])
    return pd.DataFrame(rows,columns=("root cell side sources active_empty active_sugar pos_sugar "
        "positive net voltage positive_ok net_ok voltage_ok candidate empty_spikes sugar_spikes gap near").split())


def main():
    with np.load("results/exp49j.npz") as g:
        roots,u,v,w = (g[k] for k in ["roots","pre","post","signed"])
        cut = np.isin(roots[u],[720575940622161366,720575940620541099]) & np.isin(v,g["walking"])
        assert cut.sum()==4
        changed = g["sources"]
    cells = pd.read_csv("docs/49zzah-cells.csv")
    ids = np.searchsorted(roots,sorted(cells.root.unique()))
    np.testing.assert_array_equal(roots[ids],sorted(cells.root.unique()))
    assert len(ids)==307 and not np.isin(ids,changed).any()
    keep = np.isin(v,ids)&~cut&(w!=0)
    u,v,w = u[keep],v[keep],w[keep]
    counts = []
    for h in range(8):
        rows = cells[cells.history==h].drop_duplicates("arm").set_index("arm").loc[["move","stay"]]
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            np.testing.assert_array_equal(r["roots"],roots[r["indices"]])
            counts.append(r["whole"][np.argsort(rows.sugar.to_numpy())])
    x = np.stack(counts).astype(np.int64)
    rows = []
    for j in ids:
        root = roots[j]
        subset = cells[cells.root==root].sort_values(["history","sugar"])
        mask = v==j
        pre,weights = u[mask],w[mask]
        assert len(np.unique(pre))==len(pre)
        total = x[:,:,pre].sum(axis=0)
        active = (total>0).sum(1)
        pos = ((total[1]>0)&(weights>0)).sum()
        delta = (x[:,1,pre]-x[:,0,pre])*weights
        voltage = subset.mean_mv.to_numpy().reshape(8,2)
        gaps = subset.gap_mv.to_numpy().reshape(8,2)
        np.testing.assert_array_equal(subset.spikes.to_numpy(),x[:,:,j].ravel())
        for h in range(8):
            rows.append([root,subset.cell.iloc[0],subset.side.iloc[0],h,len(pre),*active,pos,
                         delta[h,weights>0].sum(),delta[h].sum(),voltage[h,1]-voltage[h,0],
                         *x[h,:,j],gaps[h,1]])
        if root==TARGET:
            sources = pd.DataFrame(dict(source=roots[pre],weight=weights,empty=total[0],sugar=total[1],
                                        shift=delta.mean(0)))
    data = pd.DataFrame(rows,columns=("root cell side history sources active_empty active_sugar pos_sugar "
                                      "positive net voltage empty_spikes sugar_spikes gap").split())
    prior = pd.read_csv("docs/49zzai-pairs.csv").sort_values(["root","history"])
    np.testing.assert_array_equal(data[["root","history","net"]],prior[["root","history","net"]])
    stats = summarize(data)
    for side,g in stats.groupby("side"):
        silent = (g.empty_spikes+g.sugar_spikes)==0
        print(side,len(g),"median",g[["sources","active_empty","active_sugar","pos_sugar"]].median().tolist(),
              "silent",silent.sum(),"no positive silent",(silent & (g.pos_sugar==0)).sum(),
              "stages",g.positive_ok.sum(),(g.positive_ok&g.net_ok).sum(),g.candidate.sum())
    print(stats[stats.candidate|(stats.root==TARGET)].to_string(index=False))
    print(sources[sources.sugar+sources["empty"]>0].sort_values("shift").to_string(index=False)[:1200])
    data.to_csv("docs/49zzba-pairs.csv",index=False)
    stats.to_csv("docs/49zzba-summary.csv",index=False)
    sources.to_csv("docs/49zzba-pam08.csv",index=False)


if __name__=="__main__":
    main()
