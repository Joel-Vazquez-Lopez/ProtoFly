"""49zzbd. Shared vs distributed negative inputs upstream of silent PAM targets."""
import numpy as np
import pandas as pd


def reach(table,links,targets):
    rows = []
    for root,g in table[table.dominant].groupby("input_root"):
        sources = g.source.unique()
        subset = links[links.source.isin(sources)]
        sides = subset.drop_duplicates("source").side
        ends = targets.loc[subset.root.unique(),"side"]
        rows.append([root,g.label.iloc[0],g.side.iloc[0],len(sources),len(ends),
                     (sides=="left").sum(),(sides=="right").sum(),(ends=="left").sum(),
                     (ends=="right").sum(),g.empty_dominant.sum()])
    return pd.DataFrame(rows,columns=("input_root label side sources targets left_sources right_sources "
        "left_targets right_targets both").split()).sort_values(
        ["sources","targets","input_root"],ascending=[False,False,True],ignore_index=True)


def main():
    links = pd.read_csv("docs/49zzbc-links.csv").query("category=='opposed'")
    targets = pd.read_csv("docs/49zzbc-targets.csv").set_index("root")
    ref = pd.read_csv("docs/49zzbc-inputs.csv").set_index(["source","history"]).sort_index()
    with np.load("results/exp49j.npz") as g:
        roots,u,v,w = (g[k] for k in ("roots","pre","post","signed"))
        cut = np.isin(roots[u],[720575940622161366,720575940620541099]) & np.isin(v,g["walking"])
        assert cut.sum()==4
        ids = np.searchsorted(roots,sorted(links.source.unique()))
        np.testing.assert_array_equal(roots[ids],sorted(links.source.unique()))
        assert len(ids)==240 and not np.isin(ids,g["sources"]).any()
        keep = np.isin(v,ids)&~cut&(w!=0)
        u,v,w = u[keep],v[keep],w[keep]
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t",usecols=["root_id","cell_type","side"]).set_index("root_id")
    df = pd.read_csv("docs/49zzw-results.csv")
    samples = []
    for h in range(8):
        rows = df[(df.history==h)&(df.offset==0)]
        assert rows.arm.tolist()==["move","stay"] and rows.delivered.sum()==1
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            np.testing.assert_array_equal(r["roots"],roots[r["indices"]])
            samples.append(r["whole"][np.argsort(rows.delivered.to_numpy())])
    x = np.stack(samples).astype(np.int64)
    tables,records = [],[]
    for k in ids:
        mask = v==k
        pre,weights = u[mask],w[mask]
        assert len(np.unique(pre))==len(pre)
        values = x[:,:,pre]*weights
        net = values.sum(2)
        neg = -values[:,:,weights<0]
        pres = roots[pre[weights<0]]
        total = neg.sum(2)
        check = ref.loc[roots[k]]
        np.testing.assert_array_equal(total[:,1],check.positive-check.net)
        np.testing.assert_array_equal(net[:,1],check.net)
        frac = np.divide(neg,total[:,:,None],out=np.zeros_like(neg,dtype=float),where=total[:,:,None]>0)
        wins = (frac>=.5).sum(0)
        top = np.lexsort((pres,-neg[:,1].sum(0)))[0]
        for j in np.flatnonzero((neg.sum((0,1))>0)|(pres==pres[top])):
            a = ann.loc[pres[j]] if pres[j] in ann.index else None
            tables.append([roots[k],pres[j],a.cell_type if a is not None else "unknown",
                a.side if a is not None else "unknown",j==top,*neg[:,:,j].mean(0),
                *frac[:,:,j].mean(0),*wins[:,j],wins[0,j]>=7,wins[1,j]>=7])
        records.append((roots[k],pres,neg,total,net))
    table = pd.DataFrame(tables,columns=("source input_root label side largest empty_mean sugar_mean "
        "empty_share sugar_share empty_wins sugar_wins empty_dominant dominant").split())
    ranking = reach(table,links,targets)
    print(ranking.head(8).to_string(index=False))
    print("dominant sources",table[table.dominant].source.nunique(),"empty",table[table.empty_dominant].source.nunique(),
          "both",(table.dominant&table.empty_dominant).sum(),"pass",((ranking.sources>=24)&(ranking.targets>=14)).sum())
    strongest = ranking.input_root.iloc[0]
    effects = []
    for source,pres,neg,total,net in records:
        amount = neg[:,:,pres==strongest].sum(2)
        for h in range(8):
            effects.append([source,h,*total[h],*net[h],*amount[h],*(net[h]+amount[h])])
    out = pd.DataFrame(effects,columns=("source history empty_negative sugar_negative empty_net sugar_net "
        "empty_removed sugar_removed empty_after sugar_after").split())
    subset = table[table.dominant & table.input_root.eq(strongest)]
    affected = out[out.source.isin(subset.source)]
    print("shares",subset[["empty_share","sugar_share"]].mean())
    print("positive counts",(affected[["empty_net","sugar_net","empty_after","sugar_after"]]>0).sum())
    print("zero totals",(out[["empty_negative","sugar_negative"]]==0).sum())
    out.to_csv("docs/49zzbd-effects.csv",index=False)
    ranking.to_csv("docs/49zzbd-reach.csv",index=False)
    table.to_csv("docs/49zzbd-inputs.csv",index=False)


if __name__=="__main__":
    main()
