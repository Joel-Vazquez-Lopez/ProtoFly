import numpy as np
from burst import screen, commands, passed, SEEDS
from handover_report import audit
from transfer_checks import archive,tables


def test_screen():
    f = screen()
    tables(81,f)
    assert passed(f["screen"].query('mode=="memory"'))
    assert not passed(f["screen"].query('mode=="veto"'))
    from noisy import BASE,WINDOWS
    from irregular_body import signals
    for s in SEEDS:
        _,target,left,right = signals(s,BASE,WINDOWS)
        d = commands(s,"memory")
        for t in np.flatnonzero(d.carry.to_numpy()[1:]):
            side = np.sign(left[t]-right[t])
            issued = d.target.iloc[t+1]
            assert side*issued>0 and any(np.isclose(issued,target[t-j]*.75**j) for j in range(1,min(3,t)+1))


def test_body():
    tables(81,audit(archive(81,["memory"]),["memory"],commands))


def test_exact_substitutions():
    from noisy import BASE,WINDOWS
    from irregular_body import signals
    from pooled_pause import commands as baseline
    for s in SEEDS:
        _,target,left,right = signals(s,BASE,WINDOWS)
        side = np.where((left+right>=1)&(np.abs(left-right)>=.4*(left+right)),np.sign(left-right),0)
        coherent = (side!=0)&(side==np.r_[0,side[:-1]])
        veto = coherent & (side*target<0)
        expected = np.where(veto,0.,target)
        carried = np.zeros(len(side),dtype=bool)
        for t in np.flatnonzero(coherent & (expected==0)):
            for lag in range(1,min(3,t)+1):
                if side[t-lag]!=side[t]:
                    break
                if side[t]*target[t-lag]>0:
                    expected[t] = target[t-lag]*.75**lag
                    carried[t] = True
                    break
        d = commands(s,"memory").iloc[1:]
        np.testing.assert_array_equal(d.veto,veto)
        np.testing.assert_array_equal(d.carry,carried)
        np.testing.assert_allclose(d.target,expected,rtol=0,atol=1e-14)
        np.testing.assert_array_equal(d.walking,baseline(s).walking.iloc[1:])
