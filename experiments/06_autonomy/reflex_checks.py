"""Audit A60 from the published per-leg sensor and pose archives."""
import numpy as np
import pandas as pd
from reflex_report import BASE,MODES,audit,interval
from reflex import response
from noisy_body import trace


def test_response():
    assert response(1,6,0)==1
    assert response(.8,6,0)==response(1,0,0)==response(1,6,31)==.55
    s = np.zeros((60,25))
    s[[12,21,59],7] = 1
    m = interval(s,60)
    assert m["longest_ms"]==37 and m["zero_ms"]==47


def test_archive():
    data = {}
    for mode in (*MODES,"ramp"):
        with np.load(BASE+mode+".npz") as f:
            data.update(dict(f))
    assert len(data)==50*6
    d,e,g,falls = audit(data)
    for name,frame in zip(["histories","epochs","gates","falls"],[d,e,g,falls]):
        pd.testing.assert_frame_equal(frame,pd.read_csv(BASE+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-10,rtol=1e-10)
    assert len(d)==48 and len(g)==63 and len(falls)==3
    with np.load("docs/phase2-a59-body.npz") as original:
        for key in original.files:
            if key in data:
                np.testing.assert_allclose(data[key],original[key],atol=1e-7,rtol=0)
    for row in d.itertuples():
        prefix = f"{row.seed}_{row.mode}_"
        a = data[prefix+"poses"]
        sensor = data[prefix+"sensor"]
        assert list(data[prefix+"legs"])==["lf","lm","lh","rf","rm","rh"]
        command = trace(row.seed,"a56")
        np.testing.assert_array_equal(command.walking.iloc[1:],data[prefix+"control"][:,3])
        turn = 0.
        for r in command.iloc[1:].itertuples():
            if r.clear_turn:
                turn = 0.
            for _ in range(500):
                turn += (r.target-turn)*.001
            assert abs(a[r.step,1]-turn)<1e-10
        assert row.upright==bool((1-2*(sensor[:,1]**2+sensor[:,2]**2)>=.8).all())
        assert row.upright_pause==(row.upright and row.pause)
        for ep in e[(e.seed==row.seed)&(e["mode"]==row.mode)].itertuples():
            yaw = ep.side*np.angle(np.exp(1j*np.diff(a[ep.start:ep.end+1,5]))).sum()
            np.testing.assert_allclose(yaw,ep.signed_yaw,atol=1e-9)
