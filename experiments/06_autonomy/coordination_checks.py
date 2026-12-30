"""Recompute the paired tables and check A56 boundary cases."""
import numpy as np
import pandas as pd
from coordination import BASE,sustained
from coordination_report import audit


def test_sustained():
    x = [0,2,1,3,2,0,1,4,0,3,0,0]
    assert list(sustained(x))==[False,False,False,False,True,True,False,True,True,True,True,False]
    assert list(sustained(x[:5]))==list(sustained(x))[:5]


def test_results():
    with np.load(BASE+"body.npz") as f:
        assert len(f.files)==21
        data = dict(f)
    d,e,f,g = audit(data)
    for name,frame in zip(["histories","epochs","forced","gates"],[d,e,f,g]):
        pd.testing.assert_frame_equal(frame,pd.read_csv(BASE+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-10,rtol=1e-10)
    assert len(d)==16 and len(e)==56 and len(g)==11
    for row in e.itertuples():
        a = data[f"{row.seed}_sustained"]
        rot = np.angle(np.exp(1j*np.diff(a[row.start:row.end+1,5])))
        np.testing.assert_allclose(row.side*rot.sum(),row.new_yaw,atol=1e-10)
    for row in f.itertuples():
        if row.walking==e[(e.seed==row.seed)&(e.start==row.start)].end.item()-row.start:
            np.testing.assert_allclose(row.original,row.forced,atol=1e-7)
