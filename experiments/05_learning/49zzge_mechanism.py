"""Audit the current synapse handler and hypothetical terminal masks."""
import ast
from importlib import import_module
from pathlib import Path

import numpy as np
import pandas as pd

fz = import_module("49zzfz_spread")
fs = import_module("49zzfs_silence")


def collect():
    n = pd.read_csv("data/raw/flywire/neurons.csv.gz",usecols=["root_id","nt_type"])
    return n[n.root_id.isin(fz.fy.nodes()[0].root)].fillna("unlabelled")


def handler():
    tree = ast.parse(Path("src/protofly/connectome/network.py").read_text())
    signs = next(ast.literal_eval(a.value) for a in tree.body if isinstance(a,ast.Assign)
                 and getattr(a.targets[0],"id",None)=="NT_SIGN")
    calls = [node for node in ast.walk(tree) if isinstance(node,ast.Call) and getattr(node.func,"id",None)=="Synapses"]
    assert len(calls)==1
    opts = {k.arg:k.value for k in calls[0].keywords}
    assert set(opts)=={"model","on_pre","delay"}
    assert ast.literal_eval(opts["model"])=="w : volt" and ast.literal_eval(opts["on_pre"])=="g += w"
    assert signs["DA"]==1
    return signs


def audit(n):
    pam,mb = fz.fy.nodes()
    assert n.root_id.is_unique and set(n.root_id)==set(pam.root)
    e = pd.read_csv("docs/49zzfy-edges.csv")
    signs = n.set_index("root_id").nt_type.map(handler()).fillna(0)
    np.testing.assert_array_equal(e.signed,e.syn_count*e.pam.map(signs))
    with np.load("docs/49zzgb-replay.npz") as f:
        spikes = np.stack([np.bincount(j[:,0],minlength=307) for j in np.split(f["events"],np.cumsum(f["lengths"])[:-1])])
    with np.load("docs/49zzfx-replay.npz") as f:
        cb = f["control"][32:,1].min(1)>=2
    g = pd.read_csv("docs/49zzgb-order.csv")
    targets = pd.read_csv("docs/49zzgb-targets.csv")
    beta = pd.read_csv("docs/49zzcg-model.csv").iloc[:30]
    reader = targets.root.isin(beta.feature[beta.beta!=0].astype("int64"))
    rows = []
    for k in [1,2,3,4,5,307,0]:
        selected = pam.root if k==307 else g.root.head(k)
        active = spikes[:,pam.root.isin(selected)].any(1) if k else cb
        q = fs.panels(active[:,None])
        hits = np.concatenate([q[c] for c in ["A_c","B_c","full_c"]]).reshape(6,8,1)
        fp = sum(int(q[c].sum()) for c in ["A_d","B_d","full_d","omit"])
        mask = targets.root.isin(e.target[e.pam.isin(selected)&(e.signed!=0)])
        ratios = [targets.reduction[mask&m].sum()/targets.reduction[m].sum()
                  for m in [targets.side=="left",targets.side=="right",reader]]
        if 0<k<=5:
            np.testing.assert_allclose(ratios[:2],g.iloc[k-1][["left","right"]].astype(float))
        rows.append([str(k) if k else "CB0573",mask.sum(),*ratios,min(ratios)>=.8,
                     hits.sum(),fp,bool(fs.reliable(hits)[0] and fp==0)])
    return pd.DataFrame(rows,columns="prefix targets left right reader coverage hits errors gate".split())


if __name__=="__main__":
    n = collect()
    s = audit(n)
    print(n.nt_type.value_counts())
    print(s.to_string(index=False))
    n.to_csv("docs/49zzge-labels.csv",index=False)
    s.to_csv("docs/49zzge-summary.csv",index=False)
