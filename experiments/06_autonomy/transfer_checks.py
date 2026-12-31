"""Reproduce the transfer series from the public recordings."""
import numpy as np
import pandas as pd
import transfer, pause_source, ambiguity, pooled_pause
from handover_report import audit, SEEDS, MODES


def tables(exp,frames):
    for name,d in frames.items():
        pd.testing.assert_frame_equal(d,pd.read_csv(f"docs/phase2-a{exp}-{name}.csv"),
            check_dtype=False,check_exact=False,atol=1e-9,rtol=1e-9)


def archive(exp,modes):
    data = {}
    for mode in modes:
        with np.load(f"docs/phase2-a{exp}-{mode}.npz") as f:
            data.update(dict(f))
    return data


def test_transfer():
    a,b = transfer.analyze()
    tables(67,dict(restarts=a,trace=b))
    assert len(a)==170 and len(b)==170*61
    with np.load("docs/phase2-a68-reproduction.npz") as fresh, np.load("docs/phase2-a66-original.npz") as orig:
        for k in ["up","poses"]:
            np.testing.assert_allclose(fresh[k],orig["657014_original_"+k],atol=1e-7,rtol=0)


def test_handover():
    tables(68,audit(archive(68,MODES),MODES))


def test_commands():
    tables(69,pause_source.analyze())
    tables(70,ambiguity.analyze())
    tables(71,ambiguity.analyze(pooled_pause.commands))
    for seed in SEEDS:
        d = pooled_pause.commands(seed)
        x,_,l,r = ambiguity.signals(seed,ambiguity.noisy.BASE,240)
        alive = held = False
        for i,count in enumerate(x):
            prior = 0 if i==0 else x[i-1]
            alive = count>=4 or min(count,prior)>=2 or (alive and max(count,prior)>=2)
            a = np.arange(max(0,i-7),i+1)
            a = a[a>max(np.flatnonzero((l+r)[:i+1]<1),default=-1)]
            if not len(a):
                held = False
            else:
                ratios = abs(l[a]-r[a])/(l[a]+r[a])
                if held:
                    held = not (ratios.mean()>.45 or ratios[-2:].min()>=.4)
                else:
                    held = len(a)>=5 and ratios.mean()<.35
            assert d.walking.iloc[i+1]==(alive and not held)
