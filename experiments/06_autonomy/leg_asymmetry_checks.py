"""A110 verification from the two public trace archives."""
import numpy as np
import pandas as pd
from transfer_checks import tables
from leg_asymmetry_report import analyze, load, correlations, FIELDS, MIRROR, PAIRS, LEGS


def test_signs_and_ranks():
    np.testing.assert_array_equal(MIRROR,[-1,1,-1,1,-1,1,1,1,1,1,1,1,1,1,1,-1,-1,-1,-1])
    y = np.array([3,3,5,8,1])
    r = correlations(np.column_stack([y,-y,y*0]),y)
    np.testing.assert_allclose(r[:2],[1,-1])
    assert np.isnan(r[2])


def test_archive():
    frames = analyze(load(True))
    tables(110,frames)
    t = frames["turns"]
    assert t.seed.nunique()==16 and len(t)==129
    assert (t.ms>=50).all() and (t.walking_ms>=50).all()
    assert len(frames["screen"])==48 and len(frames["checkpoint"])==33
    legs = frames["legs"].set_index(["seed","epoch","period","history","leg"])
    pairs = frames["pairs"].set_index(["seed","epoch","period","pair"])
    for j,pair in enumerate(PAIRS):
        def leg(h,k):
            return legs.xs((h,LEGS[k]),level=("history","leg"))[FIELDS].to_numpy()
        left = leg("H",j)-leg("N",j)
        right = leg("H",j+3)-leg("N",j+3)
        check = pairs.xs(pair,level="pair")[FIELDS].to_numpy()
        np.testing.assert_allclose(left-right*MIRROR,check,atol=1e-10,equal_nan=True)
    full = pairs.xs("whole",level="period")
    early = pairs.xs("early",level="period")
    later = pairs.xs("later",level="period").reindex(full.index).fillna(0.)
    ms = np.repeat(t.ms.to_numpy(),3)[:,None]
    np.testing.assert_allclose(full.to_numpy()*ms,early.to_numpy()*50+later.to_numpy()*(ms-50),atol=1e-9)
    np.testing.assert_allclose(full.moment,full.yFx+full.minus_xFy+full.couple,atol=1e-10)
    assert (frames["validation"].relative<=.01).all()
