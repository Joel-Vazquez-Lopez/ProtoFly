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
