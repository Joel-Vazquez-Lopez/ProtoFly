"""49zzbb. Anatomical and active coverage of zero-signed PAM afferents."""
import ast
from importlib import import_module
from pathlib import Path
import numpy as np
import pandas as pd

passes = import_module("49zzai_taste").passes


def constant(path,name):
    tree = ast.parse(Path(path).read_text())
    return ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign)
                                 and getattr(n.targets[0],"id",None)==name))


def main():
    source = "experiments/00_connectome_validation/32_unlabelled_nt_diagnostic.py"
    signs = constant("src/protofly/connectome/network.py","NT_SIGN")
    targets = pd.read_csv("docs/49zzba-summary.csv").set_index("root")
    pairs = pd.read_csv("docs/49zzba-pairs.csv").set_index("root")
    with np.load("results/exp49j.npz") as g:
        roots = g["roots"]
        mask = np.isin(roots[g["post"]],targets.index)
        u,v,w = (g[k][mask] for k in ["pre","post","signed"])
    edges = pd.DataFrame(dict(pre_root_id=roots[u],post_root_id=roots[v],signed=w,idx=u))
    directory = Path("data/raw/flywire")
    nd = pd.read_csv(directory/"neurons.csv.gz",usecols=["root_id","nt_type"]).set_index("root_id")
    ann = pd.read_csv(constant(source,"ANN"),sep="\t",usecols=["root_id","top_nt"],low_memory=False)
    other = ann.set_index("root_id").top_nt.map(constant(source,"NT_MAP")).map(signs)
    chunks = pd.read_csv(directory/"connections_princeton.csv.gz",chunksize=250000,
                         usecols=["pre_root_id","post_root_id","syn_count","nt_type"])
    raw = pd.concat([c[c.pre_root_id.isin(edges.pre_root_id)] for c in chunks])
    assert raw.groupby("pre_root_id").nt_type.nunique().max()<=1
    conn = raw.groupby("pre_root_id").nt_type.first().map(signs)
    raw = raw[raw.post_root_id.isin(targets.index)]
    counts = raw.groupby(["pre_root_id","post_root_id"]).syn_count.sum()
    assert len(edges)==len(counts)
    edges = edges.join(counts,on=["pre_root_id","post_root_id"],validate="one_to_one")
    nt = edges.pre_root_id.map(nd.nt_type)
    np.testing.assert_array_equal(edges.signed,nt.map(signs).fillna(0)*edges.syn_count)
    edges["missing"] = nt.isna()
    b,c = edges.pre_root_id.map(conn),edges.pre_root_id.map(other)
    edges["status"] = np.select([edges.signed!=0,b.isna()|c.isna(),b!=c,b>0],
                                 ["signed","unknown","disagree","positive"],default="negative")
    df = pd.read_csv("docs/49zzw-results.csv")
    samples = []
    for h in range(8):
        rows = df[(df.history==h)&(df.offset==0)]
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            samples.append(r["whole"][np.argsort(rows.delivered.to_numpy())])
    x = np.stack(samples).astype(np.int64)
    results,raw_pairs = [],[]
    for k,target in targets.iterrows():
        a = edges[edges.post_root_id==k]
        zero = a.signed==0
        assert (~zero).sum()==target.sources
        positive = a.status=="positive"
        active = x[:,1,a.idx.to_numpy()].sum(0)>0
        idx = a.idx[positive].to_numpy()
        extra = (x[:,1,idx]-x[:,0,idx]) @ a.syn_count[positive].to_numpy()
        total = extra+pairs.loc[k].positive.to_numpy()
        selected = target.empty_spikes+target.sugar_spikes==0 and target.pos_sugar==0
        results.append([k,target.side,len(a),zero.sum(),a.missing.sum(),(zero&~a.missing).sum(),
                        (zero&active).sum(),*(a.status.eq(label).sum() for label in
                        ["unknown","disagree","negative","positive"]),(positive&active).sum(),
                        selected,passes(extra),passes(total)])
        raw_pairs.extend([k,h,extra[h],total[h]] for h in range(8))
    out = pd.DataFrame(results,columns=("root side anatomical zero missing unmapped active_zero unknown "
                                       "disagree negative positive active_positive selected extra_ok total_ok").split())
    assert out.selected.sum()==137
    print(out.groupby("side").sum(numeric_only=True).drop(columns="root").T)
    print("rescued", (out.selected&(out.active_positive>0)).sum(),"joint",(out.extra_ok&out.total_ok).sum())
    print(out[out.root==720575940610569028].to_string(index=False))
    out.to_csv("docs/49zzbb-coverage.csv",index=False)
    pd.DataFrame(raw_pairs,columns=["root","history","extra","total"]).to_csv("docs/49zzbb-pairs.csv",index=False)


if __name__=="__main__":
    main()
