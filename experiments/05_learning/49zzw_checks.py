"""Balanced placement, paired orientation and drive reconstruction tests."""
from importlib import import_module

import numpy as np
import pandas as pd

schedule = import_module("49zzw_schedule")
paths = import_module("49zzx_paths")


def test_schedule():
    df = schedule.load()
    assert df.seed.nunique() == len(df) == 84
    times = df.groupby(["initial","history"]).switch.first()
    assert times.groupby(level=0).apply(lambda x:sorted(x)==[7,7,8,8]).all()
    for i in [0,1]:
        g = df[df.initial==i]
        for j in range(6):
            assert len(g[g.episode==j+1].drop_duplicates(["layout","first"])) == 4
        for offset in range(4):
            assert len(g[g.episode-g.switch==offset].drop_duplicates(["layout","first"])) == 4


def test_paired_contrast_and_zero_fork():
    base = schedule.load()
    base["offset"] = base.episode-base.switch
    g = base[base.offset>=0].copy()
    frame = pd.concat([g.assign(arm="move",sugar=1-g.initial),g.assign(arm="stay",sugar=g.initial)],ignore_index=True)
    frame["row"] = frame.index
    x = np.zeros((len(frame),2))
    t = frame["first"] ^ frame.sugar
    x[frame.index,t] = np.where(frame.offset==0,0,2)
    for odor in (0,1):
        ix,d = paths.paired(frame,x,odor)
        np.testing.assert_array_equal(d,np.where(ix.offset==0,0,2))
        assert paths.stats(ix,d)["reliable"]
        bad = d.copy()
        bad[(ix.offset >= 2) & (ix.side == 1)] = 0
        assert not paths.stats(ix,bad)["reliable"]


def test_contact_map_and_losses():
    with np.load("docs/49zzx-weights.npz") as w:
        strength = w["weights"]
        assert strength.shape == (5068,30) and np.count_nonzero(strength) == 15535
        np.testing.assert_array_equal(strength.sum(1), np.load("docs/49zzj-49zzl.npz")["strength"])
    x = np.array([[[1.,0.],[0.,2.]]])
    total, per_cell = paths.drive(x,np.array([[.25,-1.]]),np.eye(2))
    np.testing.assert_allclose(total,[[.8,0.]])
    assert np.isnan(per_cell[0,0,1]) and np.isnan(per_cell[0,1,0])


def test_historical_fit():
    fit = import_module("49zzy_fit")
    model = pd.read_csv("docs/49zzy-model.csv",float_precision="round_trip")
    with np.load("docs/49zzy-training.npz") as bank:
        x = bank["counts"].astype(float)
        a,_,_,o = np.indices(x.shape[:-1])
        for _,g in model.groupby("group"):
            ids = np.searchsorted(bank["roots"],g.root)
            np.testing.assert_array_equal(bank["roots"][ids],g.root)
            mean,beta = fit.ridge(x[...,ids].reshape(-1,len(ids)),np.where(a==o,1.,-1.).ravel())
            np.testing.assert_allclose(mean,g.center,atol=1e-10)
            np.testing.assert_allclose(beta,g.beta,atol=1e-10)
