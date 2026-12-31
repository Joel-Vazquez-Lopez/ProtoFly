"""Audit the A64 archives without requiring a FlyGym installation."""
import numpy as np
import pandas as pd
from support_report import BASE, MODES, SEEDS, report, confirmed


def test_support_requires_sustained_residual_load():
    sensor = np.zeros((10, 6, 6))
    sensor[:, 0, 1] = 1
    sensor[:, 0, 3] = 1
    sensor[:, 0, 2] = [40, 41, 41, 40, 41, 42, 43, 42, 40, 40]
    sensor[:, 1, 2] = 100
    ok = confirmed(sensor, 10)
    np.testing.assert_array_equal(np.flatnonzero(ok[:, 0]), [6, 7])
    assert not ok[:, 1:].any()


def test_archive():
    data = {}
    for mode in MODES:
        with np.load(BASE+mode+".npz") as f:
            data.update(dict(f))
    with np.load("docs/phase2-a63-present.npz") as original:
        for seed in SEEDS:
            for k in ("poses", "up"):
                np.testing.assert_allclose(data[f"{seed}_original_{k}"], original[f"{seed}_present_{k}"],
                                           atol=1e-7, rtol=0)
            for mode in MODES:
                prefix = f"{seed}_{mode}_"
                np.testing.assert_allclose(data[prefix+"poses"][:, 0], np.arange(241)*.05, atol=1e-8, rtol=0)
                c = data[prefix+"control"]
                np.testing.assert_allclose(c[:, [0, 1, 3]], data[f"{seed}_original_control"][:, [0, 1, 3]])
                assert data[prefix+"sensor"].shape == (12001, 6, 6)
                np.testing.assert_array_equal(data[prefix+"sensor"][:, :, 3],
                                              data[f"{seed}_original_sensor"][:, :, 3])
                assert data[prefix+"weight"] > 0
    frames = report(data)
    for name, frame in frames.items():
        pd.testing.assert_frame_equal(frame, pd.read_csv(BASE+name+".csv"),
                                      check_dtype=False, check_exact=False, atol=1e-9, rtol=1e-9)
    assert len(frames["histories"])==48 and len(frames["epochs"])==453
    assert (frames["pairs"].support_ms<=75).all()
