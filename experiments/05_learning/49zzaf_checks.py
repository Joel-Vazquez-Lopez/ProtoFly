"""Public data checks for memory, paired readout and taste replays."""
from importlib import import_module

import numpy as np
import pandas as pd

paired = import_module("49zzag_paired")


def test_paired_model():
    actual = pd.read_csv(paired.LOCK)
    pd.testing.assert_frame_equal(actual,paired.fit())
    assert actual.loc[actual.side!="right","paired"].eq(0).all()
    for tag in ["49zzp","49zzw"]:
        df,x = paired.load(tag)
        m = paired.margins(df,x,actual.paired.to_numpy())
        rev = paired.margins(df.assign(first=1-df["first"]),x[:,::-1],actual.paired.to_numpy())
        np.testing.assert_allclose(m,rev)
        if tag=="49zzw":
            np.testing.assert_allclose(m,pd.read_csv("docs/49zzag-balanced.csv").paired,atol=1e-7)


def test_retention():
    df = pd.read_csv("docs/49zzaf-results.csv")
    assert len(df)==96
    assert (df.seed==4960000+100*df.history+10*df.context+df.draw).all()
    assert not set(df.seed).intersection(pd.read_csv("docs/49zzw-results.csv").seed)
    assert df.groupby("seed")["mode"].nunique().value_counts().to_dict()=={4:16,2:16}
    model = pd.read_csv(paired.LOCK)
    with np.load("docs/49zzaf-counts.npz") as data:
        x = data["diag"][:,:,1:]
    np.testing.assert_allclose(paired.margins(df,x,model.original.to_numpy()),df.margin,atol=1e-7)
    actual = df["mode"]=="actual"
    fresh = pd.read_csv("docs/49zzag-fresh.csv")
    np.testing.assert_array_equal(df.seed[actual],fresh.seed)
    np.testing.assert_allclose(paired.margins(df[actual],x[actual],model.paired.to_numpy()),fresh.paired,atol=1e-7)
    means,_ = import_module("49zzaf_retention").summarize(df)
    pd.testing.assert_frame_equal(means.rename_axis(columns=None),pd.read_csv("docs/49zzaf-history.csv",index_col=0))


def test_reward():
    data = pd.read_csv("docs/49zzah-cells.csv")
    assert data.groupby(["root","history"]).sugar.sum().eq(1).all()
    assert data.groupby("root").size().eq(16).all()
    assert (data.active==(data.spikes>0)).all()
    df = pd.read_csv("docs/49zzw-results.csv")
    ref = df[df.offset==0].set_index(["history","arm"])
    for row in data.drop_duplicates(["history","arm"]).itertuples():
        original = ref.loc[(row.history,row.arm)]
        assert row.mn9==original.mn9 and row.sugar==original.delivered
    s = import_module("49zzah_reward").summarize(data)
    pd.testing.assert_frame_equal(s,pd.read_csv("docs/49zzah-summary.csv"))


def test_taste_paths():
    paths = pd.read_csv("docs/49zzai-paths.csv")
    nodes = pd.read_csv("docs/49zzai-nodes.csv",index_col=0)
    for r in paths.itertuples():
        ids = list(map(int,r.roots.split("/")))
        assert len(set(ids))==len(ids)==r.edges+1 and ids[-1]==r.pam
        assert next((i for i,k in enumerate(ids) if not nodes.loc[k,"passes"]),-1)==r.first_failure
    pairs = pd.read_csv("docs/49zzai-pairs.csv")
    np.testing.assert_array_equal(pairs.route+pairs.other,pairs.net)
    cells = pd.read_csv("docs/49zzah-cells.csv")
    measured = cells.pivot(index=["root","history"],columns="sugar",values="spikes")
    np.testing.assert_array_equal(pairs.sort_values(["root","history"])[["empty","sugar"]],measured)
    summary = pd.read_csv("docs/49zzai-input.csv").set_index("root")
    for col in ["route","net","other"]:
        np.testing.assert_allclose(pairs.groupby("root")[col].mean(),summary.sort_index()[col])


def test_cb0573():
    sniffs = pd.read_csv("docs/49zzaj-sniffs.csv")
    contacts = pd.read_csv("docs/49zzaj-contacts.csv")
    for d in (sniffs,contacts):
        np.testing.assert_array_equal((d.left>0)&(d.right>0),d.detected)
    original = pd.read_csv("docs/49zzw-results.csv")
    expected = original[original.episode.isin([2,5])]
    np.testing.assert_array_equal(contacts[["history","episode","contact","mn9","delivered"]],
                                  expected[["history","episode","contact","mn9","delivered"]])
    assert len(sniffs)==232 and not sniffs.duplicated(["history","trial","slot"]).any()


def test_live_feedback():
    live = import_module("49zzak_live")
    pd.testing.assert_frame_equal(live.schedule(),pd.read_csv(live.PATH))
    df = pd.read_csv("docs/49zzak-results.csv",float_precision="round_trip")
    paths = pd.read_csv("docs/49zzak-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzak-replay.npz") as a:
        live.audit(df,paths,dict(a))
    summary,_ = live.score(df)
    pd.testing.assert_frame_equal(summary,pd.read_csv("docs/49zzak-summary.csv"))


def test_matched_stay():
    stay = import_module("49zzal_stay")
    df = pd.read_csv("docs/49zzal-results.csv",float_precision="round_trip")
    paths = pd.read_csv("docs/49zzal-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzal-replay.npz") as a:
        move = stay.audit(df,paths,dict(a))
    pd.testing.assert_frame_equal(stay.score(df,move),pd.read_csv("docs/49zzal-pairs.csv"))


def test_independent_schedule():
    df = import_module("49zzam_replication").load()
    first = df.drop_duplicates("history")
    assert first.groupby(["initial","switch"]).size().eq(2).all()
    for part in [df[df.episode<=6],df[df.episode>=df.switch]]:
        offset = part.episode if part.episode.max()==6 else part.episode-part.switch
        assert part.groupby(["initial",offset]).size().eq(4).all()
        assert part.groupby(["initial",offset,"first","layout"]).size().eq(1).all()


def test_replication_and_taste_intervention():
    d = pd.read_csv("docs/49zzam-results.csv",float_precision="round_trip")
    pairs,summary,gates = import_module("49zzw_report").metrics(d)
    assert [k for k,v in gates.items() if not v]==["both_directions"]
    pd.testing.assert_frame_equal(pairs.rename_axis(columns=None),pd.read_csv("docs/49zzam-pairs.csv"))
    assert len(summary)==8
    test = import_module("49zzan_taste")
    rows = pd.read_csv("docs/49zzan-results.csv",float_precision="round_trip")
    paths = pd.read_csv("docs/49zzan-paths.csv",float_precision="round_trip")
    with np.load("docs/49zzan-replay.npz") as a:
        assert test.audit(rows,paths,dict(a))


def test_opposite_layout():
    test = import_module("49zzao_layout")
    with np.load("docs/49zzao-counts.npz") as a:
        out,c = test.compare(test.records(),a["diag"][:,:,1:])
    assert len(out)==40
    pd.testing.assert_frame_equal(out.rename_axis("row"),pd.read_csv("docs/49zzao-results.csv",index_col="row"))
    np.testing.assert_allclose(c,pd.read_csv("docs/49zzao-contributions.csv",index_col="row"),atol=1e-7)


def test_paired_taste_forks(tmp_path,monkeypatch):
    from types import SimpleNamespace
    plan = import_module("49zzap_live")
    manifest = plan.load()
    live = import_module("49zzak_live")
    monkeypatch.setattr(plan,"load",lambda:manifest)
    monkeypatch.chdir(tmp_path)
    (tmp_path/"results").mkdir()
    edges = SimpleNamespace(trace=np.zeros(2),log=[],whole=[])
    def trial(seed,layout,first):
        edges.log.extend([[0],[1]])
        edges.whole.extend([edges.trace.copy(),edges.trace.copy()])
        return 0,np.array([1.,0.]),[1.,0.],[],[[0]*14],None,None,None
    def outcome(pose,goals,vector,target,omitted):
        return 0,0,1,1
    live.simulate(0,edges,trial,outcome,paired=True)
    for h in range(0,8,2):
        with np.load(f"results/exp49zzap_{h}.npz") as r:
            x = r["traces"]
            np.testing.assert_array_equal(x[-16:-14],x[-8:-6])
            assert x[-8,0]<0<x[-7,0]
            assert r["records"][:2,-1].all() and not r["records"][2:,-1].any()
