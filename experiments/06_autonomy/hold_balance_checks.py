"""Reproduce the A109 paired analysis from archived traces."""
import numpy as np
import pandas as pd
from hold_balance import ARMS, BASE, SEEDS, envelope
from hold_balance_report import analyze, contrasts
from transfer_checks import tables


def test_hold_envelope():
    for length in (500,1500):
        u = np.array([envelope(t,length) for t in range(length)])
        assert u.min()==0 and u.max()==1 and u[-1]==0
        assert np.all(np.diff(u[:50])>=0) and np.all(np.diff(u[-51:])<=0)
        assert np.all(u[49:-50]==1)
        assert np.max(abs(np.diff(np.r_[0.,u])))<=.03


def test_factorial():
    t = pd.DataFrame(dict(seed=[1]*4,epoch=[1]*4,side=[1]*4,arm=ARMS,
        pause_ms=[100]*4,N_leg_ticks=[0]*4,H_leg_ticks=[3,3,0,0],
        N=[.2,.1,.2,.1],H=[.9,.6,.5,.3]))
    t["gap"] = t.H-t.N
    d = contrasts(t).iloc[0]
    np.testing.assert_allclose([d.hold,d.balance,d.interaction,d.joint,d.remaining],[.15,.35,.1,.5,.2])


def test_archive():
    with np.load(BASE+"body.npz") as f:
        data = {s:{k.split("_",1)[1]:f[k] for k in f.files if k.startswith(f"{s}_")} for s in SEEDS}
    frames = analyze(data)
    tables(109,frames)
    t = frames["turns"].set_index(["seed","epoch","arm"])
    wide = t.gap.unstack("arm")
    d = frames["contrasts"].set_index(["seed","epoch"])
    np.testing.assert_allclose(d.joint,wide.native-wide.both,atol=1e-10)
    np.testing.assert_allclose(d.hold_minus_balance,d.hold-d.balance,atol=1e-10)
    np.testing.assert_allclose(d.interaction,wide.native-wide.retarget-wide.suppress+wide.both,atol=1e-10)
    for h in ("N","H"):
        yaw = t[h].unstack("arm")
        np.testing.assert_array_equal(yaw.native[d.pause_ms==0],yaw.retarget[d.pause_ms==0])
        np.testing.assert_array_equal(yaw.suppress[d.pause_ms==0],yaw.both[d.pause_ms==0])
        np.testing.assert_array_equal(yaw.native[~d.corrected],yaw.suppress[~d.corrected])
        assert (t[h+"_leg_ticks"].unstack("arm")[["suppress","both"]]==0).all().all()
