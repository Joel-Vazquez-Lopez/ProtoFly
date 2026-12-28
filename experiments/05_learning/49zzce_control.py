"""49zzce. Positive control with actual and reference synaptic weights."""
from importlib import import_module
from pathlib import Path
import sys
import numpy as np
import pandas as pd

bw = import_module("49zzbw_live")


def load(freeze=False):
    return bw.load(freeze,tag="49zzce",base=502000)


def verify(edges):
    with np.load("docs/49zzcb-weights.npz") as r:
        expected = r["matrix"]
    targets = pd.Index(edges.targets).get_indexer(edges.syn.j[edges.edges])
    assert len(edges.edges)==15535 and targets.min()>=0 and edges.index.min()>=0
    observed = np.zeros_like(expected)
    np.add.at(observed,(edges.index,targets),edges.base)
    np.testing.assert_allclose(observed,expected*.000275*5,rtol=0,atol=1e-12)


def score(edges,counts):
    activity = counts[edges.index]
    base = activity@edges.base
    assert base>0
    np.testing.assert_array_equal(edges.syn.w_[edges.edges],edges.actual)
    return 1-(activity@edges.actual)/base


def reconstruct(df,a,scores):
    with np.load("docs/49zzcb-weights.npz") as r:
        weights = r["matrix"].sum(1)
    factor = import_module("49zz_drive").scale(4*a["traces"])
    drive = a["obs"]*weights
    assert (drive.sum(2)>0).all()
    loss = 1-(drive*factor[:,None,:]).sum(2)/drive.sum(2)
    mask = df.policy.to_numpy()==1
    assert (loss[df.episode==1]==0).all()
    scores[mask] = loss[mask]
    return scores


if __name__=="__main__":
    if sys.argv[1:]==["--freeze"]:
        print(load(True).groupby("history").head(1))
    else:
        bw.paired.report("49zzce",load,bw.audit_contacts,reconstruct)
