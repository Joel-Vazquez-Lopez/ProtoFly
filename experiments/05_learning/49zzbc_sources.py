"""49zzbc. Trace the silent positive PAM afferents one more step."""
import numpy as np
import pandas as pd


def classify(g):
    if g.modified.any():
        return "modified"
    for label,flag in [("no_positive",g.positive==0),
                       ("opposed",(g.positive>0)&(g.net<=0)),("net_positive",g.net>0)]:
        if flag.sum()>=7:
            return label
    return "mixed"


def main():
    targets = pd.read_csv("docs/49zzbb-coverage.csv").query("selected")
    with np.load("results/exp49j.npz") as g:
        roots,u,v,w = (g[k] for k in ["roots","pre","post","signed"])
        cut = np.isin(roots[u],[720575940622161366,720575940620541099]) & np.isin(v,g["walking"])
        assert cut.sum()==4
        w[cut]=0
        changed = g["sources"]
    mask = np.isin(v,np.searchsorted(roots,targets.root)) & (w>0)
    links = pd.DataFrame(dict(root=roots[v[mask]],source=roots[u[mask]],weight=w[mask]))
    ids = np.unique(u[mask])
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t",usecols=["root_id","cell_type","side"]).set_index("root_id")
    use = np.isin(v,ids)&(w!=0)
    u,v,w = u[use],v[use],w[use]
    df = pd.read_csv("docs/49zzw-results.csv")
    samples = []
    for h in range(8):
        rows = df[(df.history==h)&(df.offset==0)]
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            samples.append(r["whole"][np.argsort(rows.delivered.to_numpy())])
    x = np.stack(samples).astype(np.int64)
    assert not x[:,:,np.searchsorted(roots,targets.root)].any()
    assert not x[:,1,ids].any()
    all_rows = []
    for k in ids:
        incoming = v==k
        inputs = x[:,1,u[incoming]]*w[incoming]
        for h in range(8):
            all_rows.append([roots[k],h,*x[h,:,k],k in changed,inputs[h].clip(min=0).sum(),inputs[h].sum()])
    obs = pd.DataFrame(all_rows,columns="source history empty_spikes sugar_spikes modified positive net".split())
    categories = {key:classify(g) for key,g in obs.groupby("source")}
    obs.loc[obs.modified,["positive","net"]] = np.nan
    links["category"] = links.source.map(categories)
    links["type"] = links.source.map(ann.cell_type)
    links["side"] = links.source.map(ann.side)
    outcomes = []
    for r in targets.itertuples():
        cells = links[links.root==r.root]
        eligible = cells[cells.category!="modified"]
        if not len(cells):
            category = "no_edge"
        elif not len(eligible):
            category = "excluded"
        else:
            counts = eligible.category.value_counts()
            category = counts.index[0] if counts.iloc[0]*2>len(eligible) else "split"
        outcomes.append([r.root,r.side,len(cells),len(eligible),category])
    out = pd.DataFrame(outcomes,columns="root side sources eligible category".split())
    print(pd.crosstab(out.category,out.side))
    print(pd.Series(categories).value_counts(),len(links))
    print(links[links.root==720575940610569028].to_string(index=False))
    prior = pd.read_csv("docs/49zzba-pam08.csv").query("weight>0").sort_values("source")
    focus = links[links.root==720575940610569028].sort_values("source")
    np.testing.assert_array_equal(focus[["source","weight"]],prior[["source","weight"]])
    np.testing.assert_array_equal(obs.groupby("source").empty_spikes.sum().loc[prior.source],prior["empty"])
    obs.to_csv("docs/49zzbc-inputs.csv",index=False)
    links.to_csv("docs/49zzbc-links.csv",index=False)
    out.to_csv("docs/49zzbc-targets.csv",index=False)


if __name__=="__main__":
    main()
