"""Reproduce the factorial comparisons and test known synthetic effects."""
import numpy as np
import pandas as pd
from steering_cross_report import BASE, SEEDS, analyze, effects
from transfer_checks import tables


def test_known_components():
    d = pd.DataFrame(dict(seed=[1],epoch=[1],side=[1],N0=[.1],NF=[.3],HF=[.9],
                          H0=[.4],NFsoft=[.2],H0soft=[.6]))
    exact = effects(d,False).iloc[0]
    smooth = effects(d,True).iloc[0]
    np.testing.assert_allclose([exact.state,exact.fade,exact.interaction],[.45,.35,.3])
    np.testing.assert_allclose([smooth.state,smooth.fade,smooth.interaction],[.6,.2,.2])


def test_archive():
    with np.load(BASE+"body.npz") as f:
        data = {s:{k.split("_",1)[1]:f[k] for k in f.files if k.startswith(f"{s}_")} for s in SEEDS}
    frames = analyze(data)
    tables(107,frames)
    t = frames["turns"].query("walking_ms>=100")
    assert len(t)==129 and len(frames["contrasts"])==258
    for mode,suffix in [("exact",""),("smooth","soft")]:
        d = frames["contrasts"].query("mode == @mode")
        np.testing.assert_allclose(d.state_minus_fade,t["H0"+suffix]-t["NF"+suffix],atol=1e-10)
        np.testing.assert_allclose(d.state+d.fade,t.HF-t.N0,atol=1e-10)
    for seed,trace in data.items():
        for i in {k.split("_")[0] for k in trace}:
            nf = trace[f"{i}_NF_sent"]
            a,b = [trace[f"{i}_{arm}soft_sent"] for arm in ("NF","H0")]
            np.testing.assert_allclose(a+b,nf,atol=1e-12)
            np.testing.assert_array_equal(a[100:],nf[100:])
            assert not b[100:].any()
