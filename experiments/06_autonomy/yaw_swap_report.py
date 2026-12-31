"""Recompute reciprocal and sensitivity tests with the A93 scoring code."""
import numpy as np
import pandas as pd
from momentum_report import audit as reciprocal, path, SEEDS
from yaw_swap import BASE


def rate(v):
    x,y,z = v[6:9]
    return v[2]-z*(v[0]*x+v[1]*y)/(x*x+y*y)


def rotation(data,key,sham,swap,v,w,target):
    # Derive heading rate independently of the runtime cross-product method.
    for vector in [v,w,target]:
        assert abs(rate(vector)-vector[-1])<1e-8
    assert abs(rate(w)-rate(target))<1e-8
    dz = rate(target)-rate(v)
    np.testing.assert_allclose(w[:9]-v[:9],[0,0,dz,0,0,0,0,0,0],atol=1e-8,rtol=0)
    k = key+"swap_"
    for field in ["arm","rotation","centre"]:
        np.testing.assert_array_equal(data[k+field],data[key+"sham_"+field])
    R = data[k+"rotation"]
    x = int(swap["xy"])
    dv = swap["qvel"][1]-swap["qvel"][0]
    assert not np.delete(dv,np.s_[x:x+6]).any()
    np.testing.assert_allclose(R@dv[x+3:x+6],[0,0,dz],atol=1e-8,rtol=0)
    a = data[k+"arm"]
    np.testing.assert_allclose(dv[x:x+3],dz*np.array([a[1],-a[0],0]),atol=1e-8,rtol=0)
    pts = data[k+"points"]
    s = data[key+"sham_points"]
    np.testing.assert_array_equal(s[:,:8],pts[:,:8])
    np.testing.assert_array_equal(s[:,5:8],s[:,8:])
    delta = pts[:,8:]-pts[:,5:8]
    r = pts[:,2:5]-data[k+"centre"]
    np.testing.assert_allclose(delta,dz*np.c_[-r[:,1],r[:,0],np.zeros(len(r))],atol=1e-8,rtol=0)
    peak = np.linalg.norm(delta,axis=1).max(initial=0)
    return dict(rate_before=v[-1],rate_after=w[-1],rate_change=abs(dz),contact_points=len(pts),
                feet=len(np.unique(pts[:,0])),peak_contact=peak)


def audit(data):
    f = reciprocal(data,rotation)
    d = f["turns"]
    old = pd.read_csv("docs/phase2-a93-turns.csv")
    keys = ["seed","request","epoch","lag","side","history"]
    pd.testing.assert_frame_equal(d[keys],old[keys])
    np.testing.assert_allclose(d.sham,old.sham,atol=1e-7,rtol=0)
    f["comparison"] = d[keys].assign(translation=old.delta.abs(),rotation=d.delta.abs(),
                                     translation_flip=old.flip,rotation_flip=d.flip)
    return f


if __name__=="__main__":
    data = {}
    for seed in SEEDS:
        with np.load(path(95,seed,"momentum")) as f:
            data.update({f"{seed}_{k}":v for k,v in f.items()})
    frames = audit(data)
    np.savez_compressed(BASE+"forks.npz",**data)
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv",index=False)
    print(frames["gates"],frames["interval"])
    d = frames["turns"]
    print(d.groupby(["history","lag","side"])[["strong","new_loss","flip","correct_change"]].sum())
    print(d[d.large].groupby(["history","lag","side"]).closed.agg(["sum","size"]))
    print(d[["delta50","delta","rate_change","peak_contact"]].abs().describe())
    print(d[d.different|d.flip][["seed","request","epoch","history","sham","donor","swap","flip"]])
