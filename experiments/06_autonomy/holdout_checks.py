"""Recompute the independent A74–75 results and check causal sensory gating."""
import numpy as np
from transfer_checks import archive, tables
from independent import SEEDS, BASE, schedule, rates, verify
from holdout_report import audit, chosen, commands
from irregular_body import signals


def test_independent_inputs():
    assert len({tuple(schedule(s)) for s in SEEDS})==16
    assert len({rates(s).tobytes() for s in SEEDS})==16
    for s in SEEDS:
        verify(s)
        assert schedule(s)[-1][1]<=220


def test_validation():
    candidate = chosen()
    data = archive(75,["original",candidate])
    tables(75,audit(data))
    for seed in SEEDS:
        x,target,l,r = signals(seed,BASE,240)
        alive = held = False
        side = 0
        turn = 0.
        cmd = commands(seed,candidate)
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
            if l[i]+r[i]>=1 and abs(l[i]-r[i])>=.4*(l[i]+r[i]) and np.sign(l[i]-r[i])!=side:
                side = np.sign(l[i]-r[i])
                turn = 0.
            for _ in range(500):
                turn += .001*(target[i]-turn)
            assert abs(turn-cmd.turn.iloc[i+1])<1e-9
            assert cmd.walking.iloc[i+1]==(alive and not held)
            assert bool(data[f"{seed}_original_control"][i,3])==alive


def test_error_partition():
    from holdout_errors import analyze
    f = analyze()
    tables(78,f)
    a = f["errors"]
    np.testing.assert_allclose(a.supportive+a.opposing+a.held,a.yaw,atol=1e-10)
    assert a.groupby("mode").size().nunique()==1
