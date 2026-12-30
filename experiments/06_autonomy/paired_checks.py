"""Recompute the paired comparison and check timing boundaries and pause overlap."""
import numpy as np
import pandas as pd
from paired_report import BASE, audit, drive, GE, F, START, END


def test_timing():
    t = np.array([START-1,START,START+1,END-1,END,END+1])
    edges = pd.DataFrame(dict(syn_count=[1]*6,sign=[-1,-1,1,-1,-1,-1],
                              pre_root_id=[GE[0],GE[0],F[1],GE[1],GE[1],GE[0]]))
    second = 1-.6*np.exp(-1/800)
    third = 1-(1-.4*second)*np.exp(-(END+1-START)/800)
    expected = dict(static=[1,1,0,1,1,1],omit=[1,0,0,0,1,1],
                    cue_only=[1,second,0,1,1,1],continuous=[1,second,0,1,second,third])
    for name,v in expected.items():
        np.testing.assert_allclose(drive((t,edges),name)[t],-.275*np.array(v),atol=1e-14)


def test_paired():
    d,e,g = audit()
    for name,frame in zip(["runs","effects","gates"],[d,e,g]):
        pd.testing.assert_frame_equal(frame,pd.read_csv(BASE+name+".csv"),check_dtype=False,
                                      check_exact=False,atol=1e-10,rtol=1e-10)
    assert len(d)==96 and not d.duplicated(["sequence","seed","history","rule"]).any()
    assert len(e)==16 and len(g)==5
    for row in e.itertuples():
        s = d[(d.seed==row.seed)&(d.sequence==row.sequence)]
        by = s.set_index(["history","rule"])
        assert row.gap==by.loc[("original","omit"),"cue_walk"]-by.loc[("changed","continuous"),"cue_walk"]
        failed = by.loc[("changed","continuous"),"before"]>0
        assert row.reproduced==(failed and by.loc[("original","continuous"),"before"]>0)
        assert row.rescued==(failed and by.loc[("changed","static"),"before"]==0)
