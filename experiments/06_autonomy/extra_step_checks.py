import numpy as np
from extra_step import screen, passed, commands, memory, SEEDS, REF, WINDOWS, signals
from transfer_checks import archive, tables
from handover_report import audit


def test_screen():
    f = screen()
    tables(83,f)
    assert passed(f["screen"], f["commands"])
    for seed in SEEDS:
        d = commands(seed,"memory")
        original = memory(seed,"memory")
        np.testing.assert_array_equal(d.turn,original.turn)
        _,_,l,r = signals(seed,REF,WINDOWS)
        for t in np.flatnonzero(d.extra):
            assert t>1 and original.walking.iloc[t-1] and not original.walking.iloc[t]
            assert not d.block.iloc[t]
            for i in [t-2,t-1]:
                assert l[i]+r[i]>=1 and abs(l[i]-r[i])>=.4*(l[i]+r[i])
                assert (l[i]-r[i])*d.target.iloc[t]>0
        np.testing.assert_array_equal(d.walking,original.walking|d.extra)


def test_body():
    tables(83,audit(archive(83,["memory"]),["memory"],commands))


def test_pairs():
    from step_report import paired
    tables(83,dict(paired=paired()))


def test_phase():
    from step_phase import analyze
    f = analyze()
    tables(84,f)
    assert len(f["turns"])==135
    assert (f["turns"].query('group=="prefix"').change==0).all()
