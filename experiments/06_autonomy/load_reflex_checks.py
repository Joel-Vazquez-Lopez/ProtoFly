"""Analytic controller, scoring and archive tests for A114."""
import numpy as np
from transfer_checks import tables
from load_reflex import request, Reflex
from load_reflex_report import analyze, check, compare


def test_request():
    for force in [-.6,-.15,0,.15,.6]:
        assert request(force,False,1)==0
        check(request(force,True,1),np.clip(.1*force,-.03,.03))
        assert request(force,True,-1)==-request(force,True,1)


def test_no_lookahead_and_relaxation():
    obj = Reflex.__new__(Reflex)
    obj.direction = 1
    obj.offset = np.full((2,7),.02)
    obj.ix = np.arange(14).reshape(2,7)
    obj.tick,obj.peak = 10,0.
    obj.walk = [False,True]
    angles = np.zeros(14)
    # No force sample can be used after a pause.
    for j in range(10):
        result = obj.adjust(angles,j)
        check(result,np.full(14,.02*(1-.01*(j+1))))
    check(angles,np.zeros(14))


def test_archive():
    frames = analyze(True)
    tables(114,frames)
    turns = frames["turns"]
    assert len(turns)==3*(129*2+135)
    for _,g in turns.groupby(["history","arm"]):
        assert g.seed.nunique()==16
    for _,r in frames["steering"].iterrows():
        assert r.correct==r.sham+r.gained-r.lost
    assert (frames["validation"].query('arm=="sham"').requests==0).all()
    # Null interventions cannot pass by turning less in both histories.
    null = turns[turns.arm=="sham"]
    import pandas as pd
    synthetic = pd.concat([null.assign(arm=a) for a in ("sham","yield","reverse")])
    result = compare(synthetic)
    assert not result["gates"][["load","drift","passed"]].to_numpy().any()
    check(result["pairs"].yaw,[0.]*258)
