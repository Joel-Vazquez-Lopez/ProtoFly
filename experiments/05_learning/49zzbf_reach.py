"""49zzbf. Whole-network sugar and reciprocal spike screens with PAM reach."""
import ast
from pathlib import Path

import numpy as np
import pandas as pd


def passes(delta):
    return ((delta.mean(0)>=1) & ((delta>0).sum(0)>=7)
            & ((delta[::2]>0).sum(0)>=3) & ((delta[1::2]>0).sum(0)>=3))


def main():
    with np.load("results/exp49j.npz") as g:
        roots,u,v,w = (g[k] for k in ["roots","pre","post","signed"])
        cut = np.isin(roots[u],[720575940622161366,720575940620541099]) & np.isin(v,g["walking"])
        assert cut.sum()==4
        w[cut]=0
        changed = g["sources"]
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t",usecols=["root_id","cell_type","side"]).set_index("root_id").reindex(roots)
    pam = ann.cell_type.fillna("").str.startswith("PAM").to_numpy(dtype=bool)
    source = Path("experiments/00_connectome_validation/32_unlabelled_nt_diagnostic.py").read_text()
    sugar = ast.literal_eval(next(node.value for node in ast.parse(source).body
                                  if isinstance(node,ast.Assign) and getattr(node.targets[0],"id",None)=="SUGAR_REFERENCE"))
    starts = np.isin(roots,sugar)
    assert starts.sum()==20 and pam.sum()==307 and not pam[changed].any()
    eligible = ~(starts|pam)
    trials = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    samples = []
    for h in range(8):
        rows = trials[trials.history==h]
        assert rows.initial.eq(h%2).all() and rows.arm.tolist()==["move","stay"] and rows.delivered.sum()==1
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            samples.append(r["whole"][np.argsort(rows.delivered.to_numpy())])
    x = np.stack(samples).astype(np.int64)
    delta = x[:,1]-x[:,0]
    prior = pd.read_csv("docs/49zzai-nodes.csv")
    ids = np.searchsorted(roots,prior.root_id)
    np.testing.assert_array_equal(roots[ids],prior.root_id)
    np.testing.assert_array_equal(passes(delta)[ids],prior.passes)
    measured = pd.read_csv("docs/49zzas-summary.csv").root
    end = eligible[u]&pam[v]&(w>0)
    final = pd.DataFrame(dict(mid=roots[u[end]],pam=roots[v[end]],last=w[end]))
    assert not final.duplicated(["mid","pam"]).any()
    silent = ~x.any(axis=(0,1))
    print("eligible",eligible.sum())
    responders, paths = [], []
    for condition, diff in [("sugar",delta),("empty",-delta)]:
        good = passes(diff)&eligible
        cells = ann.loc[good].copy()
        cells["condition"] = condition
        cells["shift"] = diff[:,good].mean(0)
        for h in range(8):
            cells[f"d{h}"] = diff[h,good]
        responders.append(cells.reset_index())
        direct = final[final.mid.isin(roots[good])].rename(columns={"mid":"source"}).copy()
        direct["mid"] = -1
        direct["first"] = direct["last"]
        first = good[u]&eligible[v]&(w>0)&(u!=v)&~np.isin(v,changed)
        edges = pd.DataFrame(dict(source=roots[u[first]],mid=roots[v[first]],first=w[first]))
        assert not edges.duplicated(["source","mid"]).any()
        two = edges.merge(final,on="mid")
        routes = pd.concat([direct,two],ignore_index=True)
        routes["condition"] = condition
        routes["side"] = routes.pam.map(ann.side)
        routes["strong"] = (routes["first"]>=5)&(routes["last"]>=5)
        routes["passing"] = routes.mid.isin(roots[good])
        routes["silent"] = routes.mid.isin(roots[silent])
        routes["recorded"] = routes.mid.isin(measured)
        routes["drive"] = routes.source.map(cells["shift"])*routes["first"]
        paths.append(routes)
        print(condition,len(cells))
        for name,group in routes.groupby(np.where(routes.mid==-1,"direct","two")):
            for label,sub in [("all",group),("strong",group[group.strong]),
                              ("passing",group[group.passing]),("silent",group[group.silent])]:
                print(name,label,len(sub),sub.source.nunique(),sub.mid[sub.mid!=-1].nunique(),
                      sub.groupby("side").pam.nunique().to_dict())
    all_paths = pd.concat(paths,ignore_index=True)
    candidates = all_paths.query("condition=='sugar' and silent")
    rank = candidates.drop_duplicates(["source","mid"]).groupby("mid").drive.sum().rename("total").reset_index()
    rank["strong"] = rank.mid.isin(candidates.loc[candidates.strong,"mid"])
    rank["recorded"] = rank.mid.isin(measured)
    rank["cell"] = rank.mid.map(ann.cell_type)
    rank["side"] = rank.mid.map(ann.side)
    rank = rank.sort_values(["total","mid"],ascending=[False,True])
    print(rank.query("strong and not recorded").head().to_string(index=False))
    pd.concat(responders).to_csv("docs/49zzbf-cells.csv",index=False)
    all_paths.to_csv("docs/49zzbf-paths.csv",index=False)
    rank.to_csv("docs/49zzbf-rank.csv",index=False)


if __name__ == "__main__":
    main()
