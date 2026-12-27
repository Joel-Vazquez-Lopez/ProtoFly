"""49zzar. Paired signed contact counts at weak taste relays."""
from collections import defaultdict
from importlib import import_module

import numpy as np
import pandas as pd

passes = import_module("49zzai_taste").passes
CB = import_module("49zzaj_taste_check").ROOTS


def summary(data):
    rows = []
    for k,g in data.groupby("root"):
        assert g.history.tolist()==list(range(8))
        np.testing.assert_array_equal(g.route+g.other,g.net)
        route_ok = passes(g.route.to_numpy())
        net_ok = passes(g.net.to_numpy())
        silent = (g.empty+g.sugar).sum()==0
        cancelled = route_ok and g.other.mean()<=-.5*g.route.mean()
        rows.append([k,g.cell.iloc[0],g.side.iloc[0],g.route.mean(),g.cb.mean(),g.other.mean(),g.net.mean(),
                     g.route_abs.sum()/g.total_abs.sum(),route_ok,net_ok,cancelled,silent])
    return pd.DataFrame(rows,columns="root cell side route cb other net share route_ok net_ok cancelled silent".split())


def main():
    paths = pd.read_csv("docs/49zzai-paths.csv")
    nodes = pd.read_csv("docs/49zzai-nodes.csv").set_index("root_id")
    pred = defaultdict(set)
    for row in paths[paths.first_failure==2].itertuples():
        _,a,b,_ = map(int,row.roots.split("/"))
        assert nodes.loc[a,"passes"] and not nodes.loc[b,"passes"]
        pred[b].add(a)
    assert len(pred)==9
    with np.load("results/exp49j.npz") as graph:
        roots,u,v,w = (graph[k] for k in ["roots","pre","post","signed"])
        idx = np.searchsorted(roots,sorted(pred))
        np.testing.assert_array_equal(roots[idx],sorted(pred))
        assert not np.isin(idx,graph["sources"]).any()
        cut = np.isin(roots[u],[720575940622161366,720575940620541099]) & np.isin(v,graph["walking"])
        assert cut.sum()==4
        keep = np.isin(v,idx)&~cut&(w!=0)
        u,v,w = u[keep],v[keep],w[keep]
    df = pd.read_csv("docs/49zzw-results.csv")
    samples = []
    for h in range(8):
        g = df[(df.history==h)&(df.offset==0)]
        assert g.arm.tolist()==["move","stay"] and g.initial.eq(h%2).all()
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            np.testing.assert_array_equal(roots[r["indices"]],r["roots"])
            samples.append(r["whole"][np.argsort(g.delivered.to_numpy())])
    x = np.stack(samples).astype(np.int64)
    rows = []
    for k in idx:
        root = roots[k]
        node = nodes.loc[root]
        np.testing.assert_allclose(x[:,:,k].mean(0),[node.empty,node.sugar])
        mask = v==k
        route = np.isin(roots[u[mask]],sorted(pred[root]))
        assert route.sum()==len(pred[root])
        cb = route & np.isin(roots[u[mask]],CB)
        inputs = x[:,:,u[mask]]*w[mask]
        delta = inputs[:,1]-inputs[:,0]
        for h in range(8):
            d = delta[h]
            magnitudes = abs(inputs[h,1])
            rows.append([root,node.cell_type,node.side,h,d[route].sum(),d[cb].sum(),d[~route].sum(),d.sum(),
                        magnitudes[route].sum(),magnitudes.sum(),*x[h,:,k]])
    data = pd.DataFrame(rows,columns="root cell side history route cb other net route_abs total_abs empty sugar".split())
    report = summary(data)
    print(report.round(5).to_string(index=False))
    data.to_csv("docs/49zzar-pairs.csv",index=False)
    report.to_csv("docs/49zzar-summary.csv",index=False)


if __name__=="__main__":
    main()
