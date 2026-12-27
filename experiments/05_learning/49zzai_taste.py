"""49zzai. Distinct signed inputs and passing prefixes on taste-to-PAM paths."""
import ast
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix


def graph(stimulus=None):
    with np.load("results/exp49j.npz") as g:
        roots,u,v,w = (g[k] for k in ("roots","pre","post","signed"))
        cut = np.isin(roots[u],[720575940622161366,720575940620541099]) & np.isin(v,g["walking"])
        assert cut.sum()==4
        w[cut]=0
        changed = g["sources"]
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t",usecols=["root_id","cell_class","cell_type","side"]).set_index("root_id").reindex(roots)
    kc = ann.cell_class.eq("Kenyon_Cell").to_numpy()
    pam = set(np.flatnonzero(ann.cell_type.astype(str).str.startswith("PAM")))
    assert not pam.intersection(changed)
    source = Path("experiments/00_connectome_validation/32_unlabelled_nt_diagnostic.py").read_text()
    sugar = ast.literal_eval(next(node.value for node in ast.parse(source).body
                                  if isinstance(node,ast.Assign) and getattr(node.targets[0],"id",None)=="SUGAR_REFERENCE"))
    starts = set(np.flatnonzero(np.isin(roots,sugar if stimulus is None else stimulus)))
    assert len(starts)==20
    mask = (w>=5)&~kc[u]
    mat = csr_matrix((w[mask],(u[mask],v[mask])),shape=(len(roots),)*2)
    routes = []
    def visit(path):
        j = path[-1]
        if j in pam:
            routes.append(path)
        elif len(path)<4:
            for k in mat.indices[mat.indptr[j]:mat.indptr[j+1]]:
                if k not in starts and k not in path:
                    visit(path+[int(k)])
    for start in sorted(starts):
        visit([start])
    keep = np.isin(v,list(pam)) & (w!=0)
    return roots,ann,sorted(pam),routes,u[keep],v[keep],w[keep]


def passes(x,spikes=False):
    return bool((x>0).sum()>=7 and min((x[i::2]>0).sum() for i in [0,1])>=3 and
                (x.mean()>=1 if spikes else x.mean()>0))


def main():
    roots,ann,pam,routes,u,v,w = graph()
    df = pd.read_csv("docs/49zzw-results.csv")
    samples = []
    for h in range(8):
        rows = df[(df.history==h)&(df.offset==0)]
        assert rows.initial.eq(h%2).all() and rows.arm.tolist()==["move","stay"]
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            np.testing.assert_array_equal(np.sort(r["indices"]),pam)
            np.testing.assert_array_equal(roots[r["indices"]],r["roots"])
            samples.append(r["whole"][np.argsort(rows.delivered.to_numpy())])
    x = np.stack(samples).astype(np.int64)
    delta = x[:,1]-x[:,0]
    nodes = sorted(set(pam).union(*routes))
    good = {k:passes(delta[:,k],True) for k in nodes}
    pred = {k:set() for k in pam}
    reached = [set() for _ in range(4)]
    path_rows = []
    for path in routes:
        pred[path[-1]].add(path[-2])
        failure = next((i for i,k in enumerate(path) if not good[k]),len(path))
        for i,k in enumerate(path[:failure]):
            reached[i].add(k)
        path_rows.append([len(path)-1,failure if failure<len(path) else -1,roots[path[-1]],
                          ann.side.iloc[path[-1]],"/".join(map(str,roots[path]))])
    paths = pd.DataFrame(path_rows,columns="edges first_failure pam side roots".split())
    paths.to_csv("docs/49zzai-paths.csv",index=False)
    print(pd.crosstab(paths.edges,paths.first_failure),"prefix nodes",[len(s) for s in reached])
    cells = ann.iloc[nodes][["cell_type","side"]].copy()
    cells["empty"] = x[:,0,nodes].mean(0)
    cells["sugar"] = x[:,1,nodes].mean(0)
    cells["wins"] = (delta[:,nodes]>0).sum(0)
    cells["passes"] = [good[k] for k in nodes]
    cells["silent"] = x[:,:,nodes].sum((0,1))==0
    cells.to_csv("docs/49zzai-nodes.csv")
    rows = []
    raw = []
    for k in pam:
        mask = v==k
        on = np.isin(u[mask],list(pred[k]))
        assert on.sum()==len(pred[k])
        inputs = delta[:,u[mask]]*w[mask]
        route = inputs[:,on].sum(1)
        other = inputs[:,~on].sum(1)
        net = inputs.sum(1)
        np.testing.assert_array_equal(route+other,net)
        rows.append([roots[k],ann.side.iloc[k],len(pred[k]),route.mean(),other.mean(),net.mean(),
                     passes(route),passes(net),passes(route) and other.mean()<=-.5*route.mean(),
                     x[:,:,k].sum()==0,good[k]])
        for h in range(8):
            raw.append([roots[k],h,route[h],other[h],net[h],x[h,0,k],x[h,1,k]])
    report = pd.DataFrame(rows,columns="root side predecessors route other net consistent net_ok cancelled silent passes".split())
    report.to_csv("docs/49zzai-input.csv",index=False)
    pd.DataFrame(raw,columns="root history route other net empty sugar".split()).to_csv("docs/49zzai-pairs.csv",index=False)
    print("reachable",report[report.predecessors>0].groupby("side").size())
    print(report[report.consistent].groupby("side")[["consistent","net_ok","cancelled","silent","passes"]].sum())
    print("passing to PAM",len(set(paths[paths.first_failure==-1].pam)))


if __name__=="__main__":
    main()
