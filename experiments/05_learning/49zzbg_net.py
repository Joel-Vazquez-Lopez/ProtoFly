"""49zzbg. Distinguish reliable increases from positive absolute drive."""
import numpy as np
import pandas as pd


def gate(a):
    return bool(a.mean()>0 and (a>0).sum()>=7 and min((a[i::2]>0).sum() for i in [0,1])>=3)


def summarize(pairs, rank):
    rows = []
    for mid, g in pairs.groupby("mid"):
        assert g.history.tolist()==list(range(8))
        vals = [(g[k+"_sugar"]-g[k+"_empty"]).to_numpy() for k in ["selected","positive","net"]]
        absolute = g.net_sugar.to_numpy()
        rows.append([mid,*(a.mean() for a in vals),absolute.mean(),*(gate(a) for a in vals),
                     gate(absolute),gate(-vals[-1])])
    out = rank.merge(pd.DataFrame(rows,columns="mid selected positive net absolute selected_ok positive_ok net_ok absolute_ok reverse".split()),
                     on="mid",validate="one_to_one")
    assert len(out)==len(rank)==76
    np.testing.assert_allclose(out.selected,out.total)
    out["passed"] = out[["selected_ok","positive_ok","net_ok","absolute_ok"]].all(axis=1)
    return out


def main():
    rank = pd.read_csv("docs/49zzbf-rank.csv")
    paths = pd.read_csv("docs/49zzbf-paths.csv").query("condition=='sugar' and silent")
    with np.load("results/exp49j.npz") as g:
        roots,u,v,w = (g[k] for k in ["roots","pre","post","signed"])
        cut = np.isin(roots[u],[720575940622161366,720575940620541099]) & np.isin(v,g["walking"])
        assert cut.sum()==4
        w[cut]=0
        ids = np.searchsorted(roots,rank.mid)
        assert not np.isin(ids,g["sources"]).any()
    use = np.isin(v,ids)&(w!=0)
    u,v,w = u[use],v[use],w[use]
    trials = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    samples = []
    for h in range(8):
        rows = trials[trials.history==h]
        assert rows.initial.eq(h%2).all() and rows.arm.tolist()==["move","stay"] and rows.delivered.sum()==1
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            samples.append(r["whole"][np.argsort(rows.delivered.to_numpy())])
    x = np.stack(samples).astype(np.int64)
    assert not x[:,:,ids].any()
    pairs = []
    for k in ids:
        mask = v==k
        pre = u[mask]
        chosen = np.isin(roots[pre],paths.loc[paths.mid==roots[k],"source"])
        assert (w[mask][chosen]>0).all()
        counts = x[:,:,pre]*w[mask]
        selected = counts[:,:,chosen].sum(2)
        positive = counts.clip(min=0).sum(2)
        net = counts.sum(2)
        for h in range(8):
            pairs.append([roots[k],h,*selected[h],*positive[h],*net[h],*(net-selected)[h]])
    data = pd.DataFrame(pairs,columns=["mid","history"]+[k+"_"+arm for k in
                        ["selected","positive","net","other"] for arm in ["empty","sugar"]])
    out = summarize(data,rank)
    for side,g in out.groupby("side"):
        print(side,len(g),"reverse",g.reverse.sum())
        print(g[~g.recorded].head(1).to_string(index=False))
        for col in ["selected_ok","positive_ok","net_ok","absolute_ok"]:
            g = g[g[col]]
            print(col,len(g))
        print(g[~g.recorded].sort_values(["net","mid"],ascending=[False,True]).head(3).to_string(index=False))
    data.to_csv("docs/49zzbg-pairs.csv",index=False)
    out.to_csv("docs/49zzbg-summary.csv",index=False)


if __name__ == "__main__":
    main()
