"""A113 analytic cases and archive reproduction."""
import numpy as np
from transfer_checks import tables
from stance_moment_report import analyze, load, check, split, TERMS


def test_shared():
    n,h = np.zeros((2,1,1,7))
    n[0,0] = [1,2,-6,3,3,0,0]
    h[0,0] = [1,4,-20,5,5,0,0]
    check(split(n,h,4)[0,0],[-8,-6,0,0,-2,0,-14])


def test_cancelled_and_absent():
    n,h = np.zeros((2,2,1,7))
    n[:,0] = [2,0,2,2,2,0,0]
    h[0,0] = [1,0,0,1,1,0,.2]
    check(split(n,h,3)[:,0],[[0,0,0,-2,0,.2,-1.8],[0,0,-2,0,0,0,-2]])


def test_archive():
    frames = analyze(load(True))
    tables(113,frames)
    t = frames["turns"]
    check(t[t.centre=="weighted"].total,t[t.centre=="mean"].total,1e-9)
    keys = ["seed","epoch","centre","leg"]
    whole = t[t.period=="whole"].set_index(keys).sort_index()
    for parts in [["early","later"],["walk","pause"]]:
        d = t[t.period.isin(parts)].set_index(keys)
        sums = d[TERMS].mul(d.ticks,axis=0).groupby(level=keys).sum()
        check(sums.div(whole.ticks,axis=0),whole[TERMS],1e-9)
    feet = frames["contacts"].set_index(keys).sort_index()
    check(feet.N_unmatched+feet.H_unmatched,whole.loc[feet.index,"unmatched"],1e-9)
