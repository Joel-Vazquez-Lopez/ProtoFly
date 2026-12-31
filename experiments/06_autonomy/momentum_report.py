"""A93 archive-only audit. Use each original recording as a resampling unit."""
import numpy as np
import pandas as pd
from momentum import BASE, panel, path, SEEDS


def translation(data,key,sham,swap,v,w,target):
    c,s = v[6:8]
    rotation = np.array([[c,-s],[s,c]])
    target_xy = rotation@target[8:]
    np.testing.assert_allclose(w[3:5],target_xy,atol=1e-8,rtol=0)
    np.testing.assert_allclose(w[8:],target[8:],atol=1e-8,rtol=0)
    np.testing.assert_allclose(w[[0,1,2,5,6,7]],v[[0,1,2,5,6,7]],atol=1e-8,rtol=0)
    x = int(swap["xy"])
    expected = swap["qvel"][0].copy()
    expected[x:x+2] += target_xy-v[3:5]
    np.testing.assert_allclose(expected,swap["qvel"][1],atol=1e-8,rtol=0)
    return dict(velocity_change=np.linalg.norm(w[3:5]-v[3:5]))


def measure(data,r,history,ref,validate=translation):
    prefix = f"{r.seed}_{r.request}_{r.start}_"
    key = prefix+history+"_"
    other = "native" if history=="return" else "return"
    fields = ("qpos","qvel","xy","velocity","poses","up","control")
    sham,swap = ({k:data[key+arm+"_"+k] for k in fields} for arm in ("sham","swap"))
    v,w = swap["velocity"]
    target = data[prefix+other+"_sham_velocity"][0]
    np.testing.assert_array_equal(sham["velocity"],np.stack([v,v]))
    np.testing.assert_array_equal(sham["qpos"],swap["qpos"])
    np.testing.assert_array_equal(sham["qvel"][0],sham["qvel"][1])
    np.testing.assert_array_equal(sham["qvel"][0],swap["qvel"][0])
    diagnostics = validate(data,key,sham,swap,v,w,target)
    np.testing.assert_array_equal(sham["control"][:,[0,1,3]],swap["control"][:,[0,1,3]])
    np.testing.assert_array_equal(sham["poses"][0],swap["poses"][0])
    np.testing.assert_array_equal(sham["poses"][:,1],swap["poses"][:,1])
    i,z = r.start-r.request,r.end-r.request
    for name,lo,hi in [("poses",i,z+1),("control",i,z),("up",50*i,50*z+1)]:
        np.testing.assert_allclose(sham[name],ref[f"{r.seed}_{r.request}_{history}_{name}"][lo:hi],atol=1e-7,rtol=0)
    for arm in [sham,swap]:
        assert np.isfinite(arm["poses"]).all() and np.isfinite(arm["up"]).all()
        np.testing.assert_allclose(arm["up"][::50],arm["poses"][:,6],atol=1e-9)
    a,b = [r.side*np.diff(np.unwrap(arm["poses"][:,5])).cumsum() for arm in [sham,swap]]
    original,donor = (r.before,r.after) if history=="native" else (r.after,r.before)
    assert abs(a[-1]-original)<1e-7
    gap = abs(original-donor)
    residual = abs(b[-1]-donor)
    stable = swap["up"].min()>=.8
    return dict(seed=r.seed,request=r.request,epoch=r.epoch,lag=r.lag,side=r.side,history=history,
                prior_unstable=ref[f"{r.seed}_{r.request}_{history}_up"][:50*i].min()<.8,large=r.large,
                **diagnostics,sham=a[-1],donor=donor,swap=b[-1],
                gap=gap,residual=residual,delta50=b[0]-a[0],delta=b[-1]-a[-1],
                min_sham=sham["up"].min(),min_swap=swap["up"].min(),stable=stable,
                new_loss=not stable and sham["up"].min()>=.8,closed=stable and residual<=gap/2,
                strong=stable and abs(b[-1]-a[-1])>=.05,flip=(a[-1]>0)!=(b[-1]>0),
                different=(original>0)!=(donor>0),correct_change=int(b[-1]>0)-int(a[-1]>0))


def audit(data,validate=translation):
    with np.load("docs/phase2-a91-forks.npz") as ref:
        d = pd.DataFrame([measure(data,r,h,ref,validate) for r in panel().itertuples() for h in ["native","return"]])
    p = d.groupby(["seed","request","epoch","lag","side","large"],as_index=False).agg(
        arms=("history","size"),closures=("closed","sum"),strong=("strong","any"),unstable=("new_loss","sum"))
    assert len(p)==168 and (p.arms==2).all() and d.different.sum()==8
    p["both"] = p.closures==2
    h = p[p.large].groupby("seed").agg(large=("large","size"),both=("both","sum"))
    assert h.large.sum()==60 and len(h)==16
    ix = np.random.default_rng(693000).integers(0,16,size=(10000,16))
    frac = h.both.to_numpy()[ix].sum(1)/h.large.to_numpy()[ix].sum(1)
    interval = pd.DataFrame([dict(fraction=h.both.sum()/60,lower=np.quantile(frac,.025),upper=np.quantile(frac,.975))])
    h = h.join(p.groupby("seed").agg(pairs=("epoch","size"),strong=("strong","sum"),losses=("unstable","sum")))
    gates = pd.DataFrame([("primary","reciprocal",h.both.sum(),30),("primary","histories",(h.both>0).sum(),8),
                          ("secondary","strong",p.strong.mean(),.2),("secondary","histories",(h.strong>0).sum(),8),
                          ("both","new_losses",d.new_loss.sum(),0)],columns=["test","criterion","observed","threshold"])
    gates["passed"] = np.where(gates.test=="both",gates.observed==0,gates.observed>=gates.threshold)
    return dict(turns=d,pairs=p,histories=h.reset_index(),interval=interval,gates=gates)


if __name__=="__main__":
    data = {}
    for seed in SEEDS:
        with np.load(path(93,seed,"momentum")) as f:
            data.update({f"{seed}_{k}":x for k,x in f.items()})
    frames = audit(data)
    np.savez_compressed(BASE+"forks.npz",**data)
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv",index=False)
    print(frames["gates"],frames["interval"])
    d = frames["turns"]
    print(d.groupby(["history","lag","side"])[["strong","new_loss","flip","correct_change"]].sum())
    print(d[d.large].groupby(["history","lag","side"]).closed.agg(["sum","size"]))
    print(d[d.different].round(5).to_string(index=False))
