"""Recompute A48 and independently check the intact commands against the reference."""
import numpy as np
import pandas as pd
from cue_report import audit, BASE, F, BE, groups, ORDERS


def test_cue():
    cells,shifts,paths = audit()
    for name,d in zip(["cells","shifts","paths"],[cells,shifts,paths]):
        pd.testing.assert_frame_equal(d,pd.read_csv(BASE+name+".csv"),check_dtype=False)
    assert len(paths)==64 and paths.groupby(["sequence","seed"]).path.nunique().eq(4).all()
    assert paths.groupby(["sequence","seed"]).air_walk.nunique().eq(1).all()
    assert paths.groupby(["sequence","seed"]).air_spikes.nunique().eq(1).all()
    for row in paths[paths.path=="intact"].itertuples():
        with np.load(f"docs/phase2-{row.sequence}-{row.seed}-0.25.npz") as f:
            r,t = f["root"],f["t"]
        def count(ids):
            return np.histogram(t[np.isin(r,ids)],np.arange(141)*500)[0]
        x = count(F)
        assert x[10:30].sum()==row.air_spikes and x[30:50].sum()==row.cue_spikes
        assert count(BE)[30:50].sum()==row.be_spikes
        active = np.zeros(140,dtype=bool)
        for k,n in enumerate(x):
            active[k] = n>=4 or (k>0 and active[k-1] and max(n,x[k-1])>=2)
        assert active[30:50].sum()==row.cue_walk and active[10:30].sum()==row.air_walk
        l,h = groups(ORDERS[(row.seed-1)%2])["DNa02"][0][0]
        delta = (count([l])-count([h]))[30:50]
        if (row.seed%2==0)!=(row.sequence=="a42"):
            delta *= -1
        good = np.r_[delta[:10]>0,delta[10:]<0]
        assert good.sum()==row.correct and (good&active[30:50]).sum()==row.joint
    for target,g in cells.groupby("target"):
        totals = g.groupby("epoch")[["positive","inhibition"]].sum()
        for epoch in ["air","strong"]:
            assert shifts.loc[shifts.target==target,epoch].sum()*16==totals.loc[epoch,"positive"]-totals.loc[epoch,"inhibition"]
