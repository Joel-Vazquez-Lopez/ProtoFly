"""One step upstream of all active inputs to the pair's PAM partners."""
from importlib import import_module

import numpy as np
import pandas as pd

ha = import_module("49zzha_partners")
gz = ha.gz


def targets():
    return np.unique(gz.read("ha-sources").query("active>0").source)


def check(e,counts,posts):
    z,m,out = gz.contributions(e,counts,posts)
    ids = np.union1d(gz.read("ha-edges").source,ha.targets())
    with np.load("docs/49zzha-replay.npz") as f:
        np.testing.assert_array_equal(out,f["counts"][:,np.searchsorted(ids,posts)])
    s,g = gz.summarize(e,z,m,out,posts)
    passed = s.increase|s.decrease
    frames = [g]
    for root in np.unique(e.target[passed]):
        idx = e.target==root
        x = np.stack([z[:,idx&passed].sum(1),z[:,idx&~passed].sum(1)],axis=1)
        np.testing.assert_allclose(x.sum(1),z[:,idx].sum(1),atol=1e-8)
        q = gz.gy.score(x)
        q.insert(0,"measure",["passing","rest"])
        q.insert(0,"target",root)
        frames.append(q)
    return s,pd.concat(frames,ignore_index=True)


def audit(e,counts):
    assert len(targets())==22
    return check(e,counts,targets())


if __name__=="__main__":
    gz.run("hb",targets(),audit)
