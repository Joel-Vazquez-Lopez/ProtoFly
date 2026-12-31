"""Recompute A100 from the archived physical traces."""
import numpy as np
import pandas as pd
from transfer_checks import tables
from yaw_torque_report import analyze,summarize,BASE,SEEDS


def test_cancellation():
    leg = np.zeros((2,6,7))
    other = np.zeros((2,7))
    leg[0,0,5] = leg[1,1,6] = 1.
    assert summarize(leg,other,1)["cancellation"]==0
    leg[1,1,6] = 0
    leg[0,1,6] = 1
    other[0,5] = 2.
    assert summarize(leg,other,-1)["cancellation"]==1
    leg[0,0,5] = 3
    assert summarize(leg,other,-1)["drive"]==-.5


def test_archives():
    with np.load(BASE+"body.npz") as f:
        data = {s:{k.split("_",1)[1]:f[k] for k in f.files if k.startswith(f"{s}_")} for s in SEEDS}
    frames = analyze(data)
    tables(100,frames)
    assert frames["checks"].passed.all()
    t = frames["turns"].set_index(["seed","epoch"])
    prior = pd.read_csv("docs/phase2-a81-epochs.csv").query("epoch>0").set_index(["seed","epoch"])
    assert len(t)==135 and t.correct.sum()==115
    np.testing.assert_allclose(t.yaw,prior.loc[t.index,"signed_yaw"],atol=1e-10)
    l = frames["legs"]
    np.testing.assert_allclose(l.signed,l.xFy+l.minus_yFx+l.couple,atol=1e-10)
    for portion in ["all","early","later","walking","stopped"]:
        g = l[l.portion==portion].groupby(["seed","epoch"])
        np.testing.assert_allclose(g.signed.sum(),t[portion+"_signed"],atol=1e-10)
        np.testing.assert_allclose(g.helpful.sum()+g.opposing.sum(),t[portion+"_gross"],atol=1e-10)
    for k in ["signed","gross"]:
        np.testing.assert_allclose(t["all_"+k],t["early_"+k]+t["later_"+k],atol=1e-10)
        np.testing.assert_allclose(t["all_"+k],t["walking_"+k]+t["stopped_"+k],atol=1e-10)


def test_exposure():
    import walking_exposure
    d = pd.read_csv(BASE+"turns.csv")
    frames = walking_exposure.analyze(d)
    tables(101,frames)
    pairs = frames["pairs"]
    assert len(pairs)==20 and len(pairs.dropna())==5
    for p in pairs.itertuples():
        g = d[(d.seed==p.seed)&(d.side==p.side)]
        share = g.set_index("epoch").eval("walking_ms / ms")
        dist = abs(share[g[g.correct].epoch]-share[p.miss])
        if pd.isna(p.matched):
            assert (dist>.1).all()
        else:
            assert dist[p.matched]==dist.min() and dist.min()<=.1


def test_stop_sources():
    import stop_steering
    frames = stop_steering.analyze()
    tables(102,frames)
    t = frames["turns"].set_index(["seed","epoch"])
    w = frames["windows"]
    for s in stop_steering.STATES:
        sums = w[w.state==s].groupby(["seed","epoch"]).signed.sum().reindex(t.index,fill_value=0)
        np.testing.assert_allclose(sums,t[s+"_positive"]+t[s+"_negative"],atol=1e-10)
    np.testing.assert_allclose(t.net,t.walking_positive+t.walking_negative,atol=1e-10)
