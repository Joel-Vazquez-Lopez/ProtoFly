"""Recompute all A98 and A99 tables and check actuator symmetry."""
import numpy as np
from transfer_checks import tables
from front_pulse_report import audit, BASE
from front_contact import analyze


def test_archived_peaks():
    from pathlib import Path
    assert Path(BASE+"forks.npz").exists()
    with np.load(BASE+"forks.npz") as f:
        for leg in ("lf","rf"):
            peak = f[f"657001_{leg}_peak"]
            assert np.isclose(np.linalg.norm(peak),.02)
            for s in range(657002,657017):
                np.testing.assert_array_equal(peak,f[f"{s}_{leg}_peak"])


def test_pulses():
    with np.load(BASE+"forks.npz") as f:
        frames = audit(dict(f))
    tables(98,frames)
    d = frames["turns"]
    assert (d.groupby(["seed","epoch"]).arm.nunique()==4).all()
    assert (d.loc[~d.exposed,"delta"]==0).all()
    assert (d.loc[~d.exposed,"change"]==0).all()
    assert ((d.yaw>0)&d.stable).sum()-(d.sham>0).sum()==d.change.sum()


def test_contact_states():
    f = analyze()
    tables(99,f)
    p = f["pairs"]
    assert len(p)==len(p.drop_duplicates(["seed","epoch"]))
    for r in p.itertuples():
        if r.state in ("both","neither"):
            assert np.isnan(r.effect_gap)
        else:
            assert r.lf_grounded!=r.rf_grounded
            expected = (r.lf_effect-r.rf_effect)*(1 if r.lf_grounded else -1)
            assert abs(expected-r.effect_gap)<1e-10
