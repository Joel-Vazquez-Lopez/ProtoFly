"""Static target restriction during the 49zzcs protocol."""
from importlib import import_module

import numpy as np
import pandas as pd

gf = import_module("49zzgf_restriction")
co = import_module("49zzco_fresh")


LEADER = 720575940628783363
PEER = 720575940623381956


def selected(complement=False,freeze_leader=False,freeze_peer=False):
    m = gf.mask()
    ids = gf.fz.fy.nodes()[1].root.to_numpy()[~m if complement else m]
    if freeze_leader or freeze_peer:
        assert not (freeze_leader and freeze_peer)
        target = PEER if freeze_peer else LEADER
        assert not complement and target in ids
        ids = ids[ids!=target]
    return ids


class Restriction:
    def __init__(self,edges,roots,complement=False,freeze_leader=False,freeze_peer=False):
        p = pd.read_csv("docs/49zzfy-plastic.csv")
        pre = roots[np.asarray(edges.syn.i[edges.edges])]
        post = roots[np.asarray(edges.syn.j[edges.edges])]
        np.testing.assert_array_equal(pre,p.kc)
        np.testing.assert_array_equal(post,p.mbon)
        np.testing.assert_array_equal(edges.index,p["index"])
        np.testing.assert_allclose(edges.base,p.weight.to_numpy()*.000275*5,atol=1e-14,rtol=0)
        assert edges.gain==4
        self.keep = np.isin(post,selected(complement,freeze_leader,freeze_peer))
        assert len(np.unique(post[self.keep]))==(11 if freeze_leader or freeze_peer else 18 if complement else 12)
        assert self.keep.sum()==(10106 if freeze_peer else 10115 if freeze_leader else 4747 if complement else 10788)
        if freeze_peer:
            assert (post==PEER).sum()==682
            np.testing.assert_array_equal(self.keep,np.isin(post,selected())&(post!=PEER))
        if freeze_leader:
            assert (post==LEADER).sum()==673
            np.testing.assert_array_equal(self.keep,np.isin(post,selected())&(post!=LEADER))
        if complement:
            np.testing.assert_array_equal(self.keep,~np.isin(post,selected()))
        print("selected pairs",self.keep.sum(),flush=True)

    def apply(self,edges):
        factor = gf.fz.scale(edges.trace*edges.gain)[edges.index]
        wanted = edges.base*np.where(self.keep,factor,1.)
        edges.syn.w_[edges.edges] = wanted
        edges.actual = np.array(edges.syn.w_[edges.edges])
        check = 1-.8*np.clip(40*edges.trace[edges.index],0,1)
        np.testing.assert_array_equal(edges.actual[self.keep],(edges.base*check)[self.keep])
        np.testing.assert_array_equal(edges.actual[~self.keep],edges.base[~self.keep])


def verify(h,data,complement=False,independent=False,freeze_leader=False,freeze_peer=False):
    if independent:
        schedule = co.expanded(True,True).query("history==@h")
        np.testing.assert_array_equal(data["mask"],selected(False,freeze_leader,freeze_peer))
        np.testing.assert_array_equal(data["records"][:,:5],schedule[["episode","seed","layout","first","sugar"]])
        assert not data["traces"][0].any()
        np.testing.assert_array_equal(np.unique(data["paths"][:,0]),schedule.index)
        if not (freeze_leader or freeze_peer):
            return
        assert not complement
    tag = "gj" if freeze_leader or freeze_peer else "cs"
    with np.load(f"results/exp49zz{tag}_{h}.npz") as baseline:
        np.testing.assert_array_equal(data["mask"],selected(complement,freeze_leader,freeze_peer))
        if freeze_leader or freeze_peer:
            np.testing.assert_array_equal(data["traces"][1],baseline["traces"][1])
        for key in ["obs","diag","records","traces","final"]:
            np.testing.assert_array_equal(data[key][0],baseline[key][0])
        def first(x):
            return x[x[:,0]==x[0,0]]
        np.testing.assert_array_equal(first(data["paths"]),first(baseline["paths"]))


if __name__=="__main__":
    co.report(two=True,restricted=True)
