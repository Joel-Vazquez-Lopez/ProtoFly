"""A04. Signed counts at fixed activity, without a timing or causal model."""
import sys
import numpy as np
import pandas as pd

IDS = [720575940629327659,720575940604737708]
NAMES = ["off","on","withdraw","repeat"]


def collect():
    from protofly.connectome.network import build_flywire_network
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    group,syn,index,c = build_flywire_network(nd.root_id.tolist(),nd,cd)
    roots = np.array(sorted(index))
    assert len(syn)==len(c)==3732460
    np.testing.assert_array_equal([index[r] for r in roots],np.arange(len(roots)))
    for name in NAMES:
        with np.load(f"results/phase2_{name}.npz") as raw, np.load(f"docs/phase2-{name}.npz") as public:
            np.testing.assert_array_equal(roots,raw["roots"])
            np.testing.assert_array_equal(roots[public["motor"][2:4]],IDS)
            np.testing.assert_array_equal(raw["counts"],public["counts"])
    mask = c.post_root_id.isin(IDS)&(c.sign!=0)
    e = c.loc[mask].copy()
    e["weight_v"] = syn.w_[np.flatnonzero(mask)]
    a = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                    sep="\t",usecols=["root_id","cell_type","side"]).set_index("root_id")
    e = e.join(a,on="pre_root_id",validate="m:1")
    e["cell_type"] = e.cell_type.fillna("untyped")
    return e


def audit(e):
    e = e.copy()
    assert set(e.post_root_id)==set(IDS) and not e.duplicated(["pre_root_id","post_root_id"]).any()
    assert e.sign.isin([-1,1]).all() and (e.syn_count>0).all()
    np.testing.assert_allclose(e.weight_v,e.sign*e.syn_count*.000275,atol=1e-14,rtol=0)
    e["target"] = e.post_root_id.map(dict(zip(IDS,["left","right"])))
    e["shared"] = e.pre_root_id.duplicated(keep=False)
    rows,types = [],{}
    for name in NAMES:
        with np.load(f"docs/phase2-{name}.npz") as f:
            np.testing.assert_array_equal(e.post_index,e.target.map(dict(zip(["left","right"],f["motor"][2:4]))))
            e["net"] = f["counts"][e.pre_index]*e.sign*e.syn_count
        e["positive"] = e.net.clip(lower=0)
        e["negative"] = e.net.clip(upper=0)
        for shared,part in [("all",e),("shared",e[e.shared]),("exclusive",e[~e.shared])]:
            for target,g in part.groupby("target"):
                rows.append([name,shared,target,len(g),g.positive.sum(),g.negative.sum(),g.net.sum()])
        t = e.groupby(["cell_type","target"]).net.sum().unstack(fill_value=0)
        types[name] = t.left-t.right
    totals = pd.DataFrame(rows,columns="history sources target edges positive negative net".split())
    ranks = pd.DataFrame(types)
    ranks["minimum"] = ranks[["withdraw","repeat"]].min(axis=1)
    ranks = ranks.sort_values("minimum",ascending=False,kind="stable")
    gap = ranks[NAMES].sum()
    ranks["flag"] = ((ranks.on>0)&(gap.withdraw>0)&(gap["repeat"]>0)&
                     (2*ranks.withdraw>=gap.withdraw)&(2*ranks["repeat"]>=gap["repeat"]))
    return totals,ranks.reset_index()


if __name__=="__main__":
    path = "docs/phase2-a04-inputs.csv"
    if "--collect" in sys.argv:
        collect().to_csv(path,index=False)
    totals,ranks = audit(pd.read_csv(path))
    totals.to_csv("docs/phase2-a04-summary.csv",index=False)
    ranks.to_csv("docs/phase2-a04-types.csv",index=False)
    print(totals.to_string(index=False),ranks.head(8),ranks.tail(4),sep="\n")
    print("Gap and residual",ranks[NAMES].sum(),ranks[NAMES].sum()-ranks[NAMES].iloc[0])
