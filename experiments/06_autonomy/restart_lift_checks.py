"""Reproduce the A66 restart and kinematic tests from published traces."""
import numpy as np
import pandas as pd
from restart_lift_report import BASE, MODES, SEEDS, report, breakdown


def test_components():
    axis = np.array([[0., 0., 1.], [1., 0., 0.]])
    local = np.array([[2., 0., -1.], [4., 0., -1.]])
    height = np.array([1., 3.])
    gap = np.array([0., 7.5])
    parts = breakdown(height, axis, local, gap, 0)
    np.testing.assert_allclose(np.array(parts)[:, 1], [2, 4, 1, .5])
    rev = breakdown(height, axis, local, gap, 1)
    np.testing.assert_allclose(np.array(rev)[:, 0], [-2, -4, -1, -.5])


def test_archive():
    data = {}
    for mode in MODES:
        with np.load(BASE+mode+".npz") as f:
            data.update(dict(f))
    with np.load("docs/phase2-a65-original.npz") as original:
        for seed in SEEDS:
            for k in ("poses", "up", "clearance"):
                key = f"{seed}_original_{k}"
                np.testing.assert_allclose(data[key], original[key], atol=1e-7, rtol=0)
            for mode in MODES:
                prefix = f"{seed}_{mode}_"
                np.testing.assert_allclose(data[prefix+"poses"][:, 0], np.arange(241)*.05, atol=1e-8, rtol=0)
                c = data[prefix+"control"]
                np.testing.assert_allclose(c[:, [0, 1, 3]], data[f"{seed}_original_control"][:, [0, 1, 3]])
                np.testing.assert_array_equal(data[prefix+"sensor"][:, :, 3],
                                              data[f"{seed}_original_sensor"][:, :, 3])
                assert data[prefix+"actual"].shape == (401, 42)
                assert np.isfinite(data[prefix+"actual"]).all()
    frames = report(data)
    for name, frame in frames.items():
        pd.testing.assert_frame_equal(frame, pd.read_csv(BASE+name+".csv"),
                                      check_dtype=False, check_exact=False, atol=1e-9, rtol=1e-9)
    assert len(frames["histories"])==48 and len(frames["epochs"])==453
    assert len(frames["trace"])==401*2*3
