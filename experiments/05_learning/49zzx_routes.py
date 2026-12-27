"""49zzx. Freeze the historical routes and shortest paths before activity analysis."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix

TRIO = [720575940628783363,720575940623381956,720575940617552340]


def prepare():
    with np.load("results/exp49j.npz") as g:
        roots, pre, post, signed = [g[k] for k in ("roots","pre","post","signed")]
        motor = np.r_[g["steering"], g["walking"]]
        cut = np.isin(roots[pre], [720575940622161366,720575940620541099]) & np.isin(post, g["walking"])
        assert cut.sum() == 4
        targets = g["sources"]
    annotation = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                             sep="\t", usecols=["root_id","cell_type","cell_class","side"]).set_index("root_id").reindex(roots)
    kc = annotation.cell_class.eq("Kenyon_Cell").to_numpy()
    keep = (signed != 0) & ~cut & ~kc[pre]
    graph = csr_matrix((signed[keep], (pre[keep], post[keep])), shape=(len(roots),)*2)
    graph.eliminate_zeros()
    rows = []

    def add(family, path, signs=None):
        sign = -1
        route = f"{family}-{roots[path[0]]}-{roots[path[-1]]}"
        for step, k in enumerate(path):
            weight = 0 if not step else int(graph[path[step-1], k])
            if step:
                assert weight and not kc[k]
                sign *= int(np.sign(weight))
            cell = annotation.iloc[k]
            rows.append([route,family,step,k,roots[k],cell.cell_type,cell.side,weight,
                         sign if signs is None else signs[step]])

    old = pd.read_csv("docs/49zh-routes.csv")
    np.testing.assert_array_equal(roots[old["index"]], old.root)
    for _, g in old.groupby("end", sort=False):
        add("historical", g["index"].tolist(), g.sign.tolist())
    sources = np.searchsorted(roots, TRIO)
    np.testing.assert_array_equal(roots[sources], TRIO)
    for dst in motor:
        for path in import_module("49j_analyse").routes(graph,sources,dst):
            assert path[-1] == dst
            add("motor",path)
    table = pd.DataFrame(rows,columns="route family step index root type side incoming expected".split())
    assert table.route.nunique() == 32
    table.to_csv("docs/49zzx-routes.csv",index=False)
    for _, g in table[table.family == "motor"].groupby("route"):
        print(" > ".join(g.type.fillna("?")+" "+g.side.fillna("?")))
    ids = np.load("results/exp49zy.npz")["ids"]
    src = np.searchsorted(roots, ids)
    np.testing.assert_array_equal(roots[src], ids)
    weights = import_module("49z_policy").connectivity(src, targets)[0]
    np.testing.assert_array_equal(weights.sum(1), np.load("results/exp49zz_weights.npy"))
    assert np.count_nonzero(weights) == 15535
    np.savez_compressed("docs/49zzx-weights.npz", weights=weights, kc=src, targets=targets,
                        kc_roots=ids, target_roots=roots[targets])
    print("cells",table.root.nunique(), "routes",table.route.nunique())


if __name__ == "__main__":
    prepare()
