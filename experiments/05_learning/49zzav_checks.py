"""Public checks for event reconstruction and fixed-input first crossings."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.linalg import expm


def test_exact_linear_decomposition():
    step = expm(.1*np.array([[-1/20,1/20],[0,-1/5]]))
    events = np.zeros(2000)
    events[[0,1,710,1999]] = [-3,2,-1,4]
    state = np.array([-4.,-1.])
    series = [state.copy()]
    for kick in events:
        state = step @ (state+[0,kick])
        series.append(state)
    x,y = np.array(series).T
    error,initial,kernel = import_module("49zzav_balance").reconstruct(x-52,y,events)
    assert error<1e-10
    np.testing.assert_allclose(initial+kernel@events,x[1:].mean(),atol=1e-10)


def test_approach_inputs():
    obs = pd.read_csv("docs/49zzav-balance.csv").set_index(["history","root"]).sort_index()
    effects = pd.read_csv("docs/49zzav-inputs.csv")
    totals = effects.groupby(["history","root"])[["positive","negative"]].sum()
    assert len(obs)==72 and obs.status.eq("ok").all() and obs.error.max()<=1e-6
    np.testing.assert_allclose(totals,obs[["positive","negative"]],atol=1e-10)
    np.testing.assert_allclose(obs.initial+obs.net,obs.mean_v+52,atol=1e-6)
    ref = pd.read_csv("docs/49zzau-pairs.csv").set_index(["history","root"]).sort_index()
    np.testing.assert_allclose(obs.mean_v,ref.before,atol=1e-10)
    assert (obs[obs.selected].net<=-2).sum()==48


def test_crossing_boundary():
    first = import_module("49zzaw_release").first_crossing
    a = np.zeros(12000)
    assert first(-52,0,a)[1]==7
    a[2000] = 2000
    assert first(-52,0,a)[0]==0
    assert first(-52,0,np.roll(a,-1))[0]==-.1


def test_contact_replay():
    mod = import_module("49zzaw_release")
    obs = pd.read_csv("docs/49zzaw-states.csv",float_precision="round_trip")
    assert len(obs)==96
    with np.load("docs/49zzaw-events.npz") as a:
        events = a["events"]
    assert (events[:,0]>=0).all() and (events[:,1:]<=0).all()
    result = mod.replay(obs,events)
    pd.testing.assert_frame_equal(result,pd.read_csv("docs/49zzaw-crossings.csv"))
    pd.testing.assert_frame_equal(mod.summarize(result),pd.read_csv("docs/49zzaw-summary.csv"))


def test_recurrent_release():
    mod = import_module("49zzax_recurrent")
    df = pd.read_csv("docs/49zzax-results.csv")
    pd.testing.assert_frame_equal(mod.score(df),pd.read_csv("docs/49zzax-summary.csv"))
    assert ((df.relay>0)==df.sugar.astype(bool)).all()
    prior = pd.read_csv("docs/49zzah-cells.csv")
    counts = prior.groupby(["history","arm"]).spikes.sum()
    np.testing.assert_array_equal(df.set_index(["history","arm"]).old_pam.sort_index(),counts)
    cuts = pd.read_csv("docs/49zzax-inputs.csv")
    assert len(cuts)==19 and (cuts.weight_mv<0).all()
    assert df.first_ms.isna().eq(df.relay==0).all()


def test_pam_voltage():
    df = pd.read_csv("docs/49zzay-voltage.csv")
    events = pd.read_csv("docs/49zzay-events.csv")
    obs = pd.read_csv("docs/49zzax-results.csv").query("sugar==1")
    np.testing.assert_array_equal(df.spikes,events.groupby("history").size())
    np.testing.assert_array_equal(df.spikes,obs.relay)
    np.testing.assert_allclose(df.first_ms,obs.first_ms+1.9)
    np.testing.assert_allclose(df.observed,df.predicted,rtol=0,atol=1e-6)
    np.testing.assert_allclose(df.release_mean-df.base_mean,df.delta,atol=1e-10)
    np.testing.assert_allclose(df.direct+df.residual,df.delta,atol=1e-10)
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    for r in df.itertuples():
        n = 10000-np.rint(events[events.history==r.history].ms.to_numpy()*10)-19
        expected = r.weight_mv*(a*(1-a**n)/(1-a)-b*(1-b**n)/(1-b)).sum()/30000
        np.testing.assert_allclose(expected,r.direct,atol=1e-10)


def test_timing_bound():
    bounds = import_module("49zzaz_timing").calculate()
    pd.testing.assert_frame_equal(bounds,pd.read_csv("docs/49zzaz-bound.csv"))
    assert bounds.gap.min()>0
    assert (bounds.minimum*bounds.unit_mv>7).all()
    assert ((bounds.minimum-1)*bounds.unit_mv<=7).all()


def test_input_screen():
    pairs = pd.read_csv("docs/49zzba-pairs.csv")
    assert len(pairs)==307*8
    prior = pd.read_csv("docs/49zzai-pairs.csv").sort_values(["root","history"])
    np.testing.assert_array_equal(pairs[["root","history","net"]],prior[["root","history","net"]])
    stats = import_module("49zzba_recruitment").summarize(pairs)
    pd.testing.assert_frame_equal(stats,pd.read_csv("docs/49zzba-summary.csv"))


def test_sign_coverage():
    m = import_module("49zzbb_coverage")
    coverage = pd.read_csv("docs/49zzbb-coverage.csv").set_index("root")
    inputs = pd.read_csv("docs/49zzba-summary.csv").set_index("root")
    np.testing.assert_array_equal(coverage.anatomical-coverage.zero,inputs.sources)
    np.testing.assert_array_equal(coverage.zero,coverage.missing+coverage.unmapped)
    np.testing.assert_array_equal(coverage.zero,coverage[["unknown","disagree","negative","positive"]].sum(1))
    pairs = pd.read_csv("docs/49zzbb-pairs.csv")
    before = pd.read_csv("docs/49zzba-pairs.csv")
    np.testing.assert_array_equal(pairs.total,before.positive+pairs.extra)
    for k in ["extra","total"]:
        np.testing.assert_array_equal(pairs.groupby("root")[k].agg(lambda x:m.passes(x.to_numpy())),coverage[k+"_ok"])


def test_silent_sources():
    classify = import_module("49zzbc_sources").classify
    inputs = pd.read_csv("docs/49zzbc-inputs.csv")
    links = pd.read_csv("docs/49zzbc-links.csv")
    targets = pd.read_csv("docs/49zzbc-targets.csv").set_index("root")
    classes = {k:classify(g) for k,g in inputs.groupby("source")}
    assert not inputs.sugar_spikes.any()
    np.testing.assert_array_equal(links.category,links.source.map(classes))
    assert len(targets)==137 and targets.sources.sum()==len(links)
    for k,r in targets.iterrows():
        eligible = links[(links.root==k)&(links.category!="modified")]
        assert len(eligible)==r.eligible
        assert (r.category=="opposed")==((eligible.category=="opposed").sum()*2>r.eligible)
