"""49zzbe tests with an independent, public first-crossing calculation."""
from importlib import import_module

import numpy as np
import pandas as pd


def test_apl_replay():
    d = pd.read_csv("docs/49zzbe-windows.csv",float_precision="round_trip")
    assert d.eligible.all() and d.ready.all() and d.silent.all() and d.error.max() <= 1e-6
    with np.load("docs/49zzbe-events.npz") as f:
        rows, steps, kicks = (f[k].astype(dtype) for k,dtype in
                              [("row",int),("step",int),("kick",float)])
    assert rows.min()>=0 and rows.max()<len(d) and steps.min()>=0 and steps.max()<9000
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    for start in range(0,len(d),163):
        subset = d.iloc[start:start+163]
        use = (rows>=start)&(rows<start+len(subset))
        impulse = np.zeros((9000,len(subset)))
        np.add.at(impulse,(steps[use],rows[use]-start),kicks[use])
        x,y = subset.v0.to_numpy()+52,subset.g0.to_numpy()
        hit = np.full(len(x),-1)
        for t,k in enumerate(impulse):
            y = b*(y+k)
            x = a*x+(a/b-1)*y/3
            hit[(hit<0)&(x>7)] = t
        np.testing.assert_array_equal(hit,subset.first_step)


def test_apl_pairs():
    m = import_module("49zzbe_apl")
    d = pd.read_csv("docs/49zzbe-windows.csv")
    ref = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    join = d.merge(ref,on=["history","initial","arm"],validate="many_to_one")
    assert len(join)==2608 and join.sugar_x.eq(join.delivered).all()
    pd.testing.assert_frame_equal(m.screen(d),pd.read_csv("docs/49zzbe-summary.csv"))
    d["first_step"] = np.where(d.sugar==1,0,-1)
    assert m.screen(d).sugar_pass.all()
    d.loc[(d.history==0)&(d.sugar==0),"first_step"] = 1
    assert not m.screen(d).sugar_pass.any()
    d.loc[d.history==0,"eligible"] = False
    assert not m.screen(d).sugar_pass.any()
