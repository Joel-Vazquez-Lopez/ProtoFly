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


def test_public_branches_and_traces():
    report = import_module("49zzw_report")
    df = pd.read_csv("docs/49zzw-results.csv",float_precision="round_trip")
    paths_df = pd.read_csv("docs/49zzw-traces.csv",float_precision="round_trip")
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0).to_numpy()
    with np.load("docs/49zzw-replay.npz") as data:
        counts, center, side, saved, mbon, neurons = [data[k] for k in ("counts","center","side","traces","mbon","neurons")]
    scores = mbon @ beta
    np.testing.assert_allclose(scores,df[["first_score","second_score"]],atol=1e-7,rtol=0)
    np.testing.assert_array_equal(df.chosen,df["first"] ^ scores.argmax(axis=1))
    for h,g in df.groupby("history"):
        w = np.zeros(5068)
        branches = g.index[g.offset == 0]
        for x in (counts,side,saved,mbon,neurons):
            np.testing.assert_array_equal(x[branches[0]],x[branches[1]])
        for r in g.itertuples():
            if r.Index == branches[0]:
                fork = w.copy()
            if r.Index == branches[1]:
                w = fork
            np.testing.assert_array_equal(w,saved[r.Index])
            p = paths_df[(paths_df.history == h)&(paths_df.trial == r.trial)]
            report.base.audit_path(p,r)
            if r.contact>=0:
                z = counts[r.Index]-center[side[r.Index]]
                j = r.chosen ^ r.first
                delta = z[j]-z[1-j]
                w = .6*w+(1 if r.mn9>=30 else -1)*(delta/max(1.,np.linalg.norm(delta)))
    pairs,_,_ = report.metrics(df)
    pd.testing.assert_frame_equal(pairs.rename_axis(columns=None),pd.read_csv("docs/49zzw-pairs.csv"))


def test_native_stages():
    df = pd.read_csv("docs/49zzx-decisions.csv")
    stages = pd.read_csv("docs/49zzx-stages.csv")
    assert len(stages.route.unique()) == 32
    with np.load("docs/49zzw-replay.npz") as data:
        x,roots = data["neurons"],data["roots"]
    for odor in (0,1):
        ix,d = paths.paired(df,x,odor)
        for r in stages[stages.odor==odor].itertuples():
            j, = np.flatnonzero(roots==r.root)
            out = paths.stats(ix,d[:,j]*r.sign)
            for k,v in out.items():
                np.testing.assert_allclose(getattr(r,k),v,atol=1e-10)
    for _,g in stages.groupby(["route","odor"]):
        missing = g[~g.reliable]
        assert g[g.first_failure].step.tolist() == missing.step.tolist()[:1]


def test_cell_and_opposite_branch_accounting():
    df = pd.read_csv("docs/49zzx-decisions.csv")
    with np.load("docs/49zzx-attribution.npz") as a:
        contrib = a["contributions"]
    np.testing.assert_allclose(contrib.sum(1),df.margin,rtol=0,atol=1e-7)
    sub, shift = import_module("49zzaa_late").late(df,contrib)
    np.testing.assert_allclose(shift,pd.read_csv("docs/49zzaa-contributions.csv").iloc[:,1:],atol=1e-9)
    assert (df.loc[sub.other_row,"sugar"].to_numpy() != sub.sugar.to_numpy()).all()


def test_interventions():
    returns = pd.read_csv("docs/49zzz-returns.csv")
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0).to_numpy()
    with np.load("docs/49zzz-reset.npz") as d:
        scores = d["mbon"] @ beta
        off = (scores[:,0]-scores[:,1])*(1-2*returns.target_order)
        np.testing.assert_allclose(off,returns.off,atol=1e-7)
        np.testing.assert_allclose(d["contributions"].sum(axis=1),returns["shift"],atol=1e-7)
    original = pd.read_csv("docs/49zzab-results.csv")
    with np.load("docs/49zzab-counts.npz") as a:
        indices = np.searchsorted(a["roots"],model.root)
        obs = a["counts"][:,:,:,indices]
    reference = pd.read_csv("docs/49zzq-errors.csv").loc[original.row]
    raw = obs @ beta
    signed = (raw[:,:,0]-raw[:,:,1])*(1-2*reference["first"].to_numpy()[:,None])
    np.testing.assert_allclose(signed,original[["on","off"]],rtol=0,atol=1e-7)


def test_relay_inputs_and_voltage():
    pairs = pd.read_csv("docs/49zzac-pairs.csv")
    assert len(pairs) == 6*2*16
    np.testing.assert_array_equal(pairs.route+pairs.other,pairs.net)
    np.testing.assert_array_equal(pairs.excitatory+pairs.inhibitory,pairs.net)
    data = pd.read_csv("docs/49zzad-voltage.csv")
    summary = pd.read_csv("docs/49zzad-summary.csv")
    assert len(data) == 6*2*2*8
    np.testing.assert_allclose(data.peak+data.gap,-45)
    final = pairs[pairs.offset==3].set_index(["history","root","odor"])
    for arm in ("move","stay"):
        obs = data[data.arm==arm].set_index(["history","root","odor"])
        np.testing.assert_array_equal(obs.loc[final.index,"spikes"],final[arm+"_spikes"])
    for r in summary.itertuples():
        g = data[(data.cell==r.cell)&(data.odor==r.odor)]
        delta = g.pivot(index=["history","side"],columns="rewarded",values="mean_v")
        effect = delta[True]-delta[False]
        np.testing.assert_allclose(effect.mean(),r.reward_delta,atol=1e-10)
        assert r.far == (g.spikes.sum()==0 and g.gap.min()>=1)
        assert (effect>0).groupby("side").sum().tolist()==[r.left,r.right]


def test_empty_contact_interventions():
    r = pd.read_csv("docs/49zzae-returns.csv")
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0).to_numpy()
    with np.load("docs/49zzae-counts.npz") as a:
        x = a["ordered"]
    margins = (x[:,:,0]-x[:,:,1]) @ beta
    np.testing.assert_allclose(margins,r[["zero","hold","decay","actual"]],atol=1e-7)
    np.testing.assert_allclose(np.diff(margins,axis=1),r[["prior","decay_effect","update"]],atol=1e-7)
    np.testing.assert_allclose(margins[:,3]-margins[:,0],pd.read_csv("docs/49zzz-returns.csv")["shift"],atol=1e-7)
