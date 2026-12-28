"""Cross-check public KC pair and transfer diagnostics."""
from importlib import import_module

import numpy as np
import pandas as pd


def test_identity():
    ca = import_module("49zzca_identity")
    p = pd.read_csv("docs/49zzca-identity.csv")
    d = pd.read_csv("docs/49zzbz-results.csv")
    vector = ca.contrast()
    for tag,key in [("bw","prior"),("bz","symmetric")]:
        with np.load(f"docs/49zz{tag}-replay.npz") as a:
            x = a["obs"] if key=="symmetric" else a["obs"][d.trial]
        np.testing.assert_allclose((x[:,0]-x[:,1])@vector*(1-2*d["first"]),p[key])
    terms = pd.read_csv("docs/49zzca-terms.csv").set_index("trial")
    np.testing.assert_allclose(terms.sum(axis=1),d.probe_margin-d.margin,atol=1e-7)
    assert (p.new_error==(d.correct&~d.probe)).all()


def test_memory_drive():
    d = pd.read_csv("docs/49zzbz-results.csv")
    s = pd.read_csv("docs/49zzcb-stages.csv")
    with np.load("docs/49zzcb-weights.npz") as a:
        w = a["matrix"]
        assert w.shape==(5068,30) and np.count_nonzero(w)==15535
    sides = pd.read_csv("docs/49zzg-cells.csv").side
    pooled = pd.read_csv("docs/49zzcc-pooled.csv")
    with np.load("docs/49zzbw-replay.npz") as a:
        factor = import_module("49zz_drive").scale(4*a["traces"][d.trial])
        orig = a["obs"][d.trial]
    with np.load("docs/49zzbz-replay.npz") as a:
        sym = a["obs"]
    for mode,x in [("original",orig),("symmetric",sym)]:
        for side in ["all","left","right"]:
            total = w.sum(1) if side=="all" else w[:,sides==side].sum(1)
            loss = 1-((x*total)*factor[:,None,:]).sum(2)/(x@total)
            v = (loss[:,0]-loss[:,1])*(1-2*d.target_order)
            ref = s[s["mode"]==mode].efficacy if side=="all" else pooled[(pooled["mode"]==mode)&(pooled.side==side)].fraction
            np.testing.assert_allclose(v,ref,atol=1e-10)


def test_efficacy_transfer():
    cd = import_module("49zzcd_efficacy")
    prior = pd.read_csv("docs/49zzcd-summary.csv")
    with np.load("docs/49zzcb-weights.npz") as a:
        weights = a["matrix"].sum(1)
    for tag in ["w","am","ap","bw"]:
        d,rows = cd.evaluate(tag,weights)
        pd.testing.assert_frame_equal(pd.DataFrame(rows,columns=prior.columns),
                                      prior[prior.cohort==tag].reset_index(drop=True))
        assert (d.tie==(d.episode==1)).all()


def test_control_schedule():
    ce = import_module("49zzce_control")
    d = ce.load()
    assert d.groupby(["initial","switch"]).history.nunique().eq(2).all()
    assert not d.seed.isin(ce.bw.load().seed).any()
