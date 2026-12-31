"""Recount phase, sampled balance, turns and paired outcomes from A59 archives."""
import numpy as np
import pandas as pd
from stance_report import BASE,audit,trace,MODES,SEEDS
from stance import smooth


def test_transitions():
    u = np.linspace(0,1,101)
    assert smooth(0.)==0 and smooth(1.)==1 and np.all(np.diff(smooth(u))>=0)
    np.testing.assert_allclose(smooth(u)+smooth(1-u),1)
    steps = (np.arange(100)+.5)/100
    np.testing.assert_allclose([steps.sum(),(1-steps).sum()],[50,50])
    assert np.cumsum(1-steps).max()<=50.00001


def test_replays():
    with np.load(BASE+"body.npz") as f:
        assert len(f.files)==96
        data = dict(f)
    d,e,g = audit(data)
    for name,frame in zip(["histories","epochs","gates"],[d,e,g]):
        pd.testing.assert_frame_equal(frame,pd.read_csv(BASE+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-10,rtol=1e-10)
    assert len(d)==32 and len(g)==42 and len(e)==302
    for s in SEEDS:
        w = trace(s,"a56").walking.to_numpy()
        for m in MODES:
            key = f"{s}_{m}_"
            a,c = data[key+"poses"],data[key+"control"]
            phase = 0.
            for i,(before,now) in enumerate(zip(w,w[1:])):
                if m=="ramp" and before!=now:
                    if phase==0:
                        phase = .005
                    phase += .045 if now else .005
                elif now:
                    phase += .05
                assert abs(c[i,0]-phase)<1e-9
            epochs = e[(e.seed==s)&(e["mode"]==m)]
            y = np.unwrap(a[:,5])
            signs = epochs.side.to_numpy()*(y[epochs.end]-y[epochs.start])
            np.testing.assert_allclose(signs,epochs.signed_yaw,atol=1e-10)
            history = d[(d.seed==s)&(d["mode"]==m)].iloc[0]
            assert history.full==all([min(signs)>0,history.advance,history.upright,history.pause,history.recovery])
            assert history.upright==(min(data[key+"up"])>=.8 and a[0,6]>=.8)
