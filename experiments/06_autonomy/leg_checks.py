"""Audit the archived A61 experiment without FlyGym."""
import numpy as np
import pandas as pd
from leg_load import target
from leg_report import ALL, BASE, FALLS, SEEDS, audit, supported


def test_support():
    tri = np.array([[-1., -1], [1, -1], [0, 1]])
    assert supported(tri) and not supported(tri+2)
    assert not supported(tri[:2])
    assert not supported(np.array([[0., 0], [1, 0], [2, 0]]))


def test_selectivity():
    m = np.zeros((6, 2))
    np.testing.assert_array_equal(target([1, 0], m), np.ones(6))
    m[0, 0], m[3, 0] = 2., -2.
    np.testing.assert_allclose(target([1, 0], m), [.7, 1, 1, 1, 1, 1])
    np.testing.assert_allclose(target([-.05, 0], m), [1, 1, 1, .85, 1, 1])
    np.testing.assert_allclose(target([0, 1], m[:, ::-1]), target([1, 0], m))


def test_archive():
    data = {}
    for mode in ALL:
        with np.load(BASE+mode+".npz") as f:
            data.update(dict(f))
    with np.load("docs/phase2-a59-body.npz") as original:
        for seed in SEEDS:
            for mode in ["blend"]+(["ramp"] if seed in FALLS.seed.values else []):
                for kind, n in [("poses", 83), ("up", 4100)]:
                    k = f"{seed}_{mode}_{kind}"
                    np.testing.assert_allclose(data[k], original[k][:n], atol=1e-7, rtol=0)
            k = f"{seed}_local_"
            axis = data[k+"records"][:, :2]
            up = np.r_[data[k+"poses"][0, 6], data[k+"up"][:-1]]
            np.testing.assert_allclose((axis**2).sum(axis=1)+up**2, 1, atol=1e-9, rtol=0)
            for mode in ("local", "uniform"):
                a = data[f"{seed}_{mode}_poses"]
                np.testing.assert_allclose(a[:, 0], np.arange(241)*.05, atol=1e-8, rtol=0)
    for row in FALLS.itertuples():
        up = data[f"{row.seed}_{row.mode}_up"]
        assert np.flatnonzero(up < .8)[0]+1 == row.unstable_ms
    frames = audit(data)
    for name, frame in frames.items():
        pd.testing.assert_frame_equal(frame, pd.read_csv(BASE+name+".csv"),
                                      check_dtype=False, check_exact=False, atol=1e-9, rtol=1e-9)
    assert [len(frames[k]) for k in ("histories", "epochs", "gates", "windows", "legs")] == [32, 302, 42, 48, 288]
