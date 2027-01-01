"""Reproduce the A111 matched comparisons and test target symmetry."""
import numpy as np
from front_placement import pulses, PATTERNS
from front_placement_report import ACTIVE, analyze, load
from transfer_checks import tables


def test_pulse_symmetry():
    plans = [(0,np.arange(7),np.full(7,.02)),(3,np.arange(21,28),np.full(7,-.02))]
    p = {arm:pulses(3,42,signs,plans).reshape(-1,42) for arm,signs in PATTERNS.items()}
    assert not p["sham"].any()
    np.testing.assert_array_equal(p["left"],-p["right"])
    np.testing.assert_array_equal(p["widen"],-p["narrow"])
    assert not p["widen"][:200].any() and not p["widen"][1199:].any()
    assert not p["widen"][:,7:21].any() and not p["widen"][:,28:].any()
    np.testing.assert_allclose(p["widen"][299:600,:7],.02)
    np.testing.assert_allclose(p["widen"][799:1100,21:28],-.02)
    np.testing.assert_array_equal(p["left"][:,:7],p["widen"][:,:7])
    np.testing.assert_array_equal(p["left"][:,21:28],p["narrow"][:,21:28])


def test_archive():
    data = load(True)
    frames = analyze(data)
    tables(111,frames)
    t = frames["turns"].set_index(["seed","epoch","history","arm"])
    assert len(t)==1290
    for arm in ACTIVE:
        g = frames["pairs"].query("arm==@arm").set_index(["seed","epoch"])
        def cell(h,a):
            return t.xs((h,a),level=("history","arm"))
        for metric in ("yaw","moment","lateral","late"):
            diff = (cell("H","sham")[metric]-cell("H",arm)[metric])-(cell("N","sham")[metric]-cell("N",arm)[metric])
            np.testing.assert_allclose(diff,g[metric],atol=1e-10,equal_nan=True)
    for f in data.values():
        for key,plans in f.items():
            if key.endswith("_plans") and len(plans):
                assert len(set(plans[:,0]))==len(plans)
                ix = plans[:,1:8].astype(int).ravel()
                assert len(set(ix))==len(ix) and ix.min()>=0 and ix.max()<42
                assert (abs(plans[:,8:15])<=.04).all()


def test_contact_audit():
    from front_contact_audit import audit
    import pandas as pd
    frames = audit(load(True))
    tables(111,frames)
    key = ["seed","epoch","history","arm","leg"]
    d = frames["audit"].query("arm != 'sham'").set_index(key).sort_index()
    primary = pd.read_csv("docs/phase2-a111-feet.csv").set_index(key).sort_index()
    assert primary.index.equals(d.index)
    np.testing.assert_array_equal(d.registered,primary.contact.notna())
    assert (d.first_wall.dropna()>=d.first_walk[d.first_wall.notna()].fillna(40)).all()
    assert frames["timing"].query("arm=='sham' and leg=='LF'").eval("late / complete").min()>=.75
