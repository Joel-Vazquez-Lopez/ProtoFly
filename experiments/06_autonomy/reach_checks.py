"""Reproduce the A65 results from published traces without a physics install."""
import numpy as np
import pandas as pd
from reach import down, BASE, MODES, SEEDS
from reach_report import report


def test_downward_only():
    np.testing.assert_allclose(down(np.eye(3)), [0., 0., -.10])
    np.testing.assert_allclose(down(2*np.eye(3)), [0., 0., -.3/4.04])
    np.testing.assert_allclose(down(np.zeros((3, 7))), np.zeros(7))


def test_archive():
    data = {}
    for mode in MODES:
        with np.load(BASE+mode+".npz") as f:
            data.update(dict(f))
    with np.load("docs/phase2-a64-original.npz") as original:
        for seed in SEEDS:
            for k in ("poses", "up"):
                key = f"{seed}_original_{k}"
                np.testing.assert_allclose(data[key], original[key], atol=1e-7, rtol=0)
            for mode in MODES:
                prefix = f"{seed}_{mode}_"
                np.testing.assert_allclose(data[prefix+"poses"][:, 0], np.arange(241)*.05, atol=1e-8, rtol=0)
                c = data[prefix+"control"]
                np.testing.assert_allclose(c[:, [0, 1, 3]], data[f"{seed}_original_control"][:, [0, 1, 3]])
                sensor = data[prefix+"sensor"]
                np.testing.assert_array_equal(sensor[:, :, 3], data[f"{seed}_original_sensor"][:, :, 3])
                # FlyGym ContactParams ground margin is 0.001 mm.
                gaps = data[prefix+"clearance"]
                assert gaps.shape==(12001, 6)
                assert np.all(gaps[sensor[:, :, 1]>0] <= .00100001)
                assert np.all(gaps[sensor[:, :, 1]==0] >= .00099999)
    frames = report(data)
    for name, frame in frames.items():
        pd.testing.assert_frame_equal(frame, pd.read_csv(BASE+name+".csv"),
                                      check_dtype=False, check_exact=False, atol=1e-9, rtol=1e-9)
    assert len(frames["histories"])==48 and len(frames["epochs"])==453
    assert (frames["pairs"].support_ms<=40).all()
