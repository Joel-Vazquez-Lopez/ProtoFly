"""Recount A49 directly from spike times and compare with published tables."""
import pandas as pd
import numpy as np
from depression_report import audit, BASE, F, groups, ORDERS


def test_depression():
    check_commands(audit(),BASE)


def check_commands(result,base):
    d,gates = result
    for name,frame in [("summary",d),("gates",gates)]:
        pd.testing.assert_frame_equal(frame,pd.read_csv(base+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-8,rtol=1e-10)
    assert len(d)==16 and d.groupby("seed").sequence.nunique().eq(2).all()
    assert len(gates)==9 and gates.passed.eq(gates.observed>=gates.required).all()
    weak = {}
    for row in d.itertuples():
        with np.load(f"{base}{row.sequence}-{row.seed}-0.25.npz") as f:
            t,r = f["t"],f["root"]
        def count(ids):
            return np.histogram(t[np.isin(r,ids)],np.arange(141)*500)[0]
        x = count(F)
        active = np.zeros(140,dtype=bool)
        for k,n in enumerate(x):
            active[k] = n>=4 or (k>0 and active[k-1] and max(n,x[k-1])>=2)
        assert row.cue_walk==active[30:50].sum()
        assert row.post3==active[120:].sum()
        first = next((k-79 for k in range(80,140) if active[k]),-1)
        assert row.first_bin==first
        assert row.resumed==(active[10:30].sum()>=12 and not active[70:80].any() and 1<=first<=20)
        l,h = groups(ORDERS[(row.seed-1)%2])["DNa02"][0][0]
        delta = count([l])-count([h])
        if (row.seed%2==0)!=(row.sequence=="a42"):
            delta *= -1
        good = np.r_[delta[30:40]>0,delta[40:50]<0]
        assert row.joint==(good&active[30:50]).sum()
        signs = np.clip(.4*delta[60:80],-1,1).reshape(2,10).sum(1).round(8)
        weak[row.seed,row.sequence] = np.array([signs[0]<0,signs[1]>0])
    slots = sum((weak[s,"a39"]&weak[s,"a42"]).sum() for s in d.seed.unique())
    assert slots==gates.set_index("criterion").loc["weak_slots","observed"]
