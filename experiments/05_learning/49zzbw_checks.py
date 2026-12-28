"""Audit the paired behavioural run and the reader diagnostics."""
from importlib import import_module

import numpy as np
import pandas as pd


def test_live_memories():
    bw = import_module("49zzbw_live")
    d = pd.read_csv("docs/49zzbw-results.csv",float_precision="round_trip")
    paths = pd.read_csv("docs/49zzbw-paths.csv",float_precision="round_trip")
    bw.audit_contacts(d)
    with np.load("docs/49zzbw-replay.npz") as a:
        bw.paired.audit(d,paths,dict(a),bw.load)
    assert d.detected.eq(np.where(d.policy==0,d.mn9>=30,(d.left>0)&(d.right>0))).all()
    assert d.taste_ok.eq((d.contact>=0)&(d.detected==d.delivered)).all()
    for policy,g in d.groupby("policy"):
        pairs,s,gates = bw.paired.balanced.metrics(g.reset_index(drop=True))
        pd.testing.assert_frame_equal(pairs.rename_axis(columns=None),pd.read_csv(f"docs/49zzbw-pairs-{policy}.csv"))
        assert not all(gates.values())


def test_error_bound():
    d = pd.read_csv("docs/49zzbw-results.csv",float_precision="round_trip")
    m = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    with np.load("docs/49zzbw-replay.npz") as a:
        p,g,x,r = import_module("49zzbx_errors").analyze(d,a["diag"],m)
    assert g.affected.sum()==2 and p.bound.sum()==11 and p.correct.sum()==9
    assert (g.loc[~g.correct,"sugar"]==0).all()
    pd.testing.assert_frame_equal(r,pd.read_csv("docs/49zzbx-ranking.csv"))
    np.testing.assert_allclose(x.groupby("trial").contribution.sum(),g.margin,atol=1e-7)


def test_transfer():
    by = import_module("49zzby_transfer")
    ref = pd.read_csv("docs/49zzby-summary.csv")
    raw = pd.read_csv("docs/49zzby-decisions.csv")
    for tag in raw.cohort.unique():
        d,rows = by.evaluate(tag)
        pd.testing.assert_frame_equal(d.reset_index(drop=True),raw[raw.cohort==tag].reset_index(drop=True))
        pd.testing.assert_frame_equal(pd.DataFrame(rows,columns=ref.columns),ref[ref.cohort==tag].reset_index(drop=True))
    changed = raw[raw.correct!=raw.without]
    assert changed.without.eq(changed.target_side==1).all()


def test_sniff_probe():
    bz = import_module("49zzbz_sniff")
    d = pd.read_csv("docs/49zzbz-results.csv",float_precision="round_trip")
    m = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    with np.load("docs/49zzbz-replay.npz") as a:
        np.testing.assert_array_equal(a["idx"],bz.records().index)
        np.testing.assert_array_equal(a["idx"],d.trial)
        x = a["diag"][:,:,1:]@m.beta.where(m.side=="right",0).to_numpy()
        np.testing.assert_allclose(x,d[["first_probe","second_probe"]],atol=1e-7,rtol=0)
        assert np.array_equal(d.probe,(x[:,0]-x[:,1])*(1-2*d.target_order)>0)
    pd.testing.assert_frame_equal(bz.summary(d),pd.read_csv("docs/49zzbz-summary.csv"))
