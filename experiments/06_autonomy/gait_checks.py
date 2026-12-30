"""Audit A52 directly from the 50 ms pose samples."""
import numpy as np
import pandas as pd
from gait_report import BASE,audit,metrics


def test_heading_and_wrap():
    a = np.zeros((141,7))
    a[:,0] = np.arange(141)*.05
    a[:,2] = -np.arange(141)
    a[:,5] = np.where(np.arange(141)%2,np.pi-.01,-np.pi+.01)
    m = metrics(a)
    np.testing.assert_allclose([m["strong_forward"],m["strong_distance"],m["strong_path"]],20)
    a[:,5] = 0.
    assert metrics(a)["strong_forward"]==-20


def test_gait():
    with np.load(BASE+"body.npz") as f:
        assert len(f.files)==32
        data = dict(f)
    d,p,g = audit(data)
    for name,frame in zip(["summary","paired","gates"],[d,p,g]):
        pd.testing.assert_frame_equal(frame,pd.read_csv(BASE+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-10,rtol=1e-10)
    for row in d.itertuples():
        a = data[f"{row.sequence}_{row.seed}_{row.mode}"]
        xy = a[:,2]+1j*a[:,3]
        delta = np.diff(xy)
        turn = np.angle(np.exp(1j*np.diff(a[:,5])))
        forward = (delta*np.exp(-1j*(a[:-1,5]+turn/2))).real
        np.testing.assert_allclose([forward[30:50].sum(),abs(delta[70:80]).sum(),forward[120:].sum()],
                                   [row.strong_forward,row.pause_path,row.final_forward],atol=1e-10)
        assert row.steer==((1 if row.left_first else -1)*turn[30:40].sum()>0 and
                           (1 if row.left_first else -1)*turn[40:50].sum()<0)
        assert row.strong_walk==row.strong_start+row.strong_maintain+row.strong_low
    assert len(p)==16 and len(g)==6
