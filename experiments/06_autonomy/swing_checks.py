"""Reproduce the A62 scores and validate causal sensing without a physics install."""
import numpy as np
import pandas as pd
from swing import classify, solve, body
from swing_report import BASE, MODES, SEEDS, report


def test_signal():
    assert classify(.93, .95) == 1
    assert classify(.95, .93) == -1
    assert classify(.95, .951) == classify(.999, .97) == classify(-.2, .5) == 0
    np.testing.assert_allclose(body([0., 1.], np.pi/2), [1., 0.], atol=1e-12)
    np.testing.assert_allclose(solve(np.eye(3), np.array([1., 0.])), [.08, 0., 0.])
    np.testing.assert_allclose(solve(np.zeros((3, 7)), np.ones(2)), np.zeros(7))


def test_archive():
    data = {}
    for mode in MODES:
        with np.load(BASE+mode+".npz") as f:
            data.update(dict(f))
    with np.load("docs/phase2-a59-body.npz") as ref:
        for seed in SEEDS:
            for k in ("poses", "up"):
                key = f"{seed}_blend_{k}"
                np.testing.assert_allclose(data[key], ref[key], atol=1e-7, rtol=0)
            for mode in MODES:
                prefix = f"{seed}_{mode}_"
                pose = data[prefix+"poses"]
                np.testing.assert_allclose(pose[:, 0], np.arange(241)*.05, atol=1e-8, rtol=0)
                c = data[prefix+"control"]
                np.testing.assert_allclose(c[:, [0, 1, 3]], data[f"{seed}_blend_control"][:, [0, 1, 3]])
                up = np.r_[pose[0, 6], data[prefix+"up"]]
                for r in data[prefix+"events"]:
                    t = int(r[0])
                    assert classify(up[t], up[t-5]) == r[4]
                    if r[5]:
                        np.testing.assert_allclose(np.linalg.norm(r[6:8]), 1., atol=1e-9)
    frames = report(data)
    for name, frame in frames.items():
        pd.testing.assert_frame_equal(frame, pd.read_csv(BASE+name+".csv"),
                                      check_dtype=False, check_exact=False, atol=1e-9, rtol=1e-9)
    assert len(frames["histories"]) == 48 and len(frames["epochs"]) == 453
