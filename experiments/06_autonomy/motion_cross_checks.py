"""Recompute A108 and check paired attribution, impacts and velocity frames."""
import numpy as np
import pandas as pd
from motion_cross import rotate, BASE, SEEDS
from motion_cross_report import analyze, effects, local
from transfer_checks import tables


def test_rotation():
    v = np.arange(1.,13.)
    r = rotate(v,np.pi/2)
    np.testing.assert_allclose(r[:2],[-2,1])
    np.testing.assert_array_equal(v[2:],r[2:])
    np.testing.assert_allclose(local(r,np.pi/2),v)


def test_effects():
    t = effects(pd.DataFrame(dict(NN=[0.,.1],NH=[.3,.1],HN=[0.,.4],HH=[.3,.5])))
    np.testing.assert_allclose(t.motion,[.3,.05])
    np.testing.assert_allclose(t.configuration,[0,.35])
    np.testing.assert_allclose(t.interaction,[0,.1])
    np.testing.assert_allclose(t.difference,[-.3,.3])


def test_archive():
    with np.load(BASE+"body.npz") as f:
        data = {s:{k.split("_",1)[1]:f[k] for k in f.files if k.startswith(f"{s}_")} for s in SEEDS}
    frames = analyze(data)
    tables(108,frames)
    t = frames["turns"].set_index(["seed","epoch","timing"])
    f = frames["forces"]
    keys = ["seed","epoch","timing"]
    group = f.groupby(keys)
    assert (group.size()==2).all()
    for col,factor in [("peak",3),("impulse",2)]:
        expected = group["sham_"+col].transform("max").clip(lower=1)*factor
        np.testing.assert_allclose(f[col+"_limit"],expected)
    flagged = (f.peak>f.peak_limit)|(f.impulse>f.impulse_limit)
    np.testing.assert_array_equal(f.flagged,flagged)
    np.testing.assert_array_equal(t.clean,~group.flagged.any().reindex(t.index))
    a,b = [t.xs(time,level="timing") for time in ("early","late")]
    np.testing.assert_array_equal(a[["NN","HH"]],b[["NN","HH"]])
    for step in frames["gates"].itertuples():
        assert step.clean==t.xs(step.timing,level="timing").clean.sum()
