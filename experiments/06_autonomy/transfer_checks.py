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


def test_guard():
    from guard_report import command
    from pause_guard import MODES as m
    from reversal_source import analyze
    data = archive(72,m)
    tables(72,audit(data,m,command))
    with np.load("docs/phase2-a66-original.npz") as original:
        for seed in SEEDS:
            cmd = command(seed,"pause")
            delta = np.flatnonzero(cmd.walking!=cmd.baseline)
            stop = 50*(delta[0]-1) if len(delta) else 12000
            np.testing.assert_allclose(data[f"{seed}_pause_up"][:stop],original[f"{seed}_original_up"][:stop],
                                       atol=1e-7,rtol=0)
            r = data[f"{seed}_guard_restarts"]
            changed = r[r[:,4]==500]
            end = int(changed[0,0]) if len(changed) else 12000
            np.testing.assert_allclose(data[f"{seed}_guard_up"][:end],data[f"{seed}_pause_up"][:end],atol=1e-7,rtol=0)
    tables(73,dict(epochs=analyze()))


def test_yaw():
    from yaw_transfer import analyze
    f = analyze()
    tables(76,f)
    m = f["misses"]
    assert len(m)==11
    np.testing.assert_allclose(m.supportive+m.opposing+m.held,m.total,atol=1e-10)


def test_local():
    from local_restart import analyze
    f = analyze()
    tables(77,f)
    assert len(f["pairs"])==14 and len(f["trace"])==100
