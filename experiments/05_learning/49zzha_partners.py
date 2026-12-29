"""Screen direct signed inputs across the pair's PAM partners."""
from importlib import import_module

import numpy as np
import pandas as pd

gz = import_module("49zzgz_upstream")


def targets():
    return np.unique(gz.read("gw-partners").pam)


def audit(e,counts):
    posts = targets()
    assert len(posts)==17
    ref = gz.read("eb-edges")
    ref = ref[ref.target.isin(posts)]
    def ordered(d):
        return d[list(ref.columns)].sort_values(["source","target"],ignore_index=True)
    pd.testing.assert_frame_equal(ordered(ref),ordered(e))
    z,m,out = gz.contributions(e,counts,posts)
    assert not m.any()
    pam,_,_ = gz.gy.fs.ei.layout()
    with np.load("docs/49zzfs-metrics.npz") as f:
        ix = pd.Index(pam.root).get_indexer(posts)
        assert ix.min()>=0 and not f["actual"][:,ix].any() and not out.any()
        for i,root in enumerate(posts):
            np.testing.assert_allclose(z[:,e.target==root].clip(min=0).sum(1)*.275,f["drive"][:,ix[i]])
    return gz.summarize(e,z,m,out,posts)


if __name__=="__main__":
    gz.run("ha",targets(),audit)
