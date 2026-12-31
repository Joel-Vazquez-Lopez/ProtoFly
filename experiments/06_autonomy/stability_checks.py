"""A58 archive verification with independent filter and rotation calculations."""
import numpy as np
import pandas as pd
from stability_report import audit,BASE,DETAIL,RULES,trace,FALL


def test_replays():
    with np.load(BASE+"body.npz") as f:
        data = dict(f)
    assert len(data)==107
    controls,epochs,comparison,paired,criteria = audit(data)
    for name,d in zip(["controls","epochs","comparison","paired","criteria"],
                      [controls,epochs,comparison,paired,criteria]):
        pd.testing.assert_frame_equal(d,pd.read_csv(BASE+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-10,rtol=1e-10)
    assert len(epochs)==192 and len(controls)==9
    for rule in RULES:
        d = pd.read_csv(BASE+rule+"-detail.csv")
        np.testing.assert_allclose(d.to_numpy(),data["detail_"+rule],atol=1e-10)
        np.testing.assert_allclose(d.up,1-2*(d.qx**2+d.qy**2),atol=1e-10)
        np.testing.assert_allclose(d.time,np.arange(1,2001)*.001,atol=1e-9)
    for (seed,rule),group in epochs.groupby(["seed","rule"]):
        d = trace(seed,rule)
        state = 0.
        mean = []
        for r in d.iloc[1:].itertuples():
            if r.clear_turn:
                state = 0.
            total = 0.
            for _ in range(500):
                state += .001*(r.target-state)
                total += state
            mean.append(total/500)
        for row in group.itertuples():
            active = d.walking.to_numpy()[row.start+1:row.end+1]
            val = row.side*np.array(mean[row.start:row.end])[active].sum()
            np.testing.assert_allclose(val,row.filter,atol=1e-9)
            if rule=="a56":
                b = data[f"{seed}_{row.start}"]
                yaw = row.side*np.angle(np.exp(1j*np.diff(b[:,5]))).sum()
                np.testing.assert_allclose(yaw,row.fresh_yaw,atol=1e-9)
