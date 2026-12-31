"""Reproduce the A63 tables from published traces without a physics install."""
import numpy as np
import pandas as pd
from touchdown import Predictor, feature, SEEDS, BASE, MODES
from touchdown_report import report


def test_cold_start_and_bound():
    model = Predictor()
    x = feature(np.array([.2, .1]), np.array([.12, .17]))
    np.testing.assert_array_equal(model.predict(x), x[1:3])
    model.update(x, np.array([-.9, .1]))
    np.testing.assert_allclose(model.predict(x), [-.1, .1])
    assert model.n == 1


def test_archive():
    data = {}
    for mode in MODES:
        with np.load(BASE+mode+".npz") as f:
            data.update(dict(f))
    with np.load("docs/phase2-a59-body.npz") as original:
        for seed in SEEDS:
            for k in ("poses", "up"):
                key = f"{seed}_blend_{k}"
                np.testing.assert_allclose(data[key], original[key], atol=1e-7, rtol=0)
            for mode in MODES:
                prefix = f"{seed}_{mode}_"
                np.testing.assert_allclose(data[prefix+"poses"][:, 0], np.arange(241)*.05, atol=1e-8, rtol=0)
                c = data[prefix+"control"]
                np.testing.assert_allclose(c[:, [0, 1, 3]], data[f"{seed}_blend_control"][:, [0, 1, 3]])
                assert data[prefix+"contacts"].shape == (12001, 6, 2)
    frames = report(data)
    for name, frame in frames.items():
        pd.testing.assert_frame_equal(frame, pd.read_csv(BASE+name+".csv"),
                                      check_dtype=False, check_exact=False, atol=1e-9, rtol=1e-9)
    assert len(frames["histories"])==48 and len(frames["epochs"])==453
    matched = frames["placement"].query("paired")
    assert matched.valid.all() and matched.valid_base.all()
