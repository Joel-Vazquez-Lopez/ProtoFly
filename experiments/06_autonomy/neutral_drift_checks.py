"""Reproduce the A106 comparisons and test their sign and timing conventions."""
import numpy as np
from neutral_drift_report import BASE, SEEDS, runs, analyze, rotation
from transfer_checks import tables


def test_heading_wrap():
    p = np.zeros((3,7))
    p[:,5] = [-3.1,3.1,-3.1]
    d = 2*np.pi-6.2
    np.testing.assert_allclose(rotation(p),[d,-d],atol=1e-12)


def test_archive():
    data = {}
    with np.load(BASE+"body.npz") as f:
        for seed in SEEDS:
            for mode in runs(seed):
                prefix = f"{seed}_{mode}_"
                data[seed,mode] = {k[len(prefix):]:f[k] for k in f.files if k.startswith(prefix)}
    frames = analyze(data)
    tables(106,frames)
    post = frames["turns"].dropna()
    assert len(post)==129 and (post.start_ms>=50).all()
    np.testing.assert_allclose(post.extra,post.inherited-post.neutral)
    for row in frames["controls"].itertuples():
        seed = 657001 if row.mode=="continuous" else 657002
        angles = np.unwrap(data[seed,row.mode]["poses"][:,5])
        np.testing.assert_allclose(row.rad_per_s,(angles[20]-angles[-1])/11)
        seconds = frames["seconds"].query("mode == @row.mode and scored")
        assert len(seconds)==11
        np.testing.assert_allclose(seconds.right,-np.diff(angles[20::20]))
