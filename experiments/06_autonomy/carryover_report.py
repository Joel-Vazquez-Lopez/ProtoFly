"""Recompute all A91 paired turn outcomes from archived checkpoints."""
import numpy as np
import pandas as pd
from carryover import SEEDS, targets, trace, path

BASE = "docs/phase2-a91-"


def yaw(p):
    return np.unwrap(p[:,5])[-1]-p[0,5]


def measure(data,seed,refs):
    d = trace(seed)
    requests = np.flatnonzero(d.switch.to_numpy()[1:])
    walks = d.walking.to_numpy()[1:]
    rows,log = [],[]
    for i in requests:
        plan = targets(seed,i)
        z = max([i+1]+[t[3] for t in plan])
        w = np.flatnonzero(walks[i:z])
        assert w[0]==0
        back = i+w[1] if len(w)>1 else -1
        log.append([seed,i,z,len(plan),back,i==requests[0]])
        def arm(name):
            prefix = f"{seed}_{i}_{name}_"
            return {k:data[prefix+k] for k in ("integration","contacts","controller","control","poses","up","feet","velocity")}
        base = arm("native")
        for name in ["native","keep","return"]+(["continuous"] if i==requests[0] else []):
            b = arm(name)
            for k in ("integration","contacts","controller"):
                np.testing.assert_array_equal(b[k],base[k])
            for k in ("feet","poses","up","velocity"):
                np.testing.assert_array_equal(b[k][0],base[k][0])
                assert np.isfinite(b[k]).all()
            assert b["velocity"].shape==b["feet"].shape==(z-i,6)
            np.testing.assert_array_equal(b["control"][:,[0,1,3]],base["control"][:,[0,1,3]])
            np.testing.assert_array_equal(b["control"][:,3],walks[i:z])
            np.testing.assert_array_equal(b["poses"][:,1],base["poses"][:,1])
            np.testing.assert_allclose(b["up"][::50],b["poses"][:,6],atol=1e-10)
            if name in ("native","continuous"):
                ref = refs[name]
                for k,s,e in [("poses",i,z+1),("control",i,z),("up",50*i-1,50*z)]:
                    np.testing.assert_allclose(b[k],ref[k][s:e],atol=1e-7,rtol=0)
                np.testing.assert_array_equal(b["feet"],ref["sensor"][50*i:50*z:50,:,1])
                if name=="native":
                    continue
            if name in ("return","continuous"):
                one = arm("keep")
                for k,e in [("poses",2),("control",1),("up",51),("feet",1),("velocity",1)]:
                    np.testing.assert_array_equal(b[k][:e],one[k][:e])
            for j,lag,a,end,side in plan:
                u,v = max(i,a)-i,end-i
                segment = slice(u,v+1)
                before,after = [side*yaw(o["poses"][segment]) for o in (base,b)]
                pose = b["poses"][u]-base["poses"][u]
                vel = b["velocity"][u]-base["velocity"][u]
                changed = (b["feet"][u]>0)!=(base["feet"][u]>0)
                minimum = b["up"][:50*v+1].min()
                stable = minimum>=.8
                rows.append([seed,i,name,j,lag,side,i+u,end,back,lag>0 and 0<=back<i+u,
                             before,after,after-before,abs(after-before)>=.05,minimum,stable,
                             int(after>0 and stable)-int(before>0),np.linalg.norm(pose[2:4]),
                             np.arctan2(np.sin(pose[5]),np.cos(pose[5])),pose[6],np.linalg.norm(vel[3:5]),
                             vel[2],changed.sum(),*changed])
    return rows,log


def audit(data):
    rows,log = [],[]
    with np.load("docs/phase2-a81-memory.npz") as a, np.load("docs/phase2-a88-body.npz") as b:
        for seed in SEEDS:
            refs = {name:{k:f[f"{seed}_memory_{k}"] for k in ["poses","control","up","sensor"]}
                    for name,f in [("native",a),("continuous",b)]}
            x,y = measure(data,seed,refs)
            rows.extend(x)
            log.extend(y)
    d = pd.DataFrame(rows,columns=("seed request arm epoch lag side start end back eligible before after delta "
                      "large minimum stable change position heading up velocity omega contacts lf lm lh rf rm rh").split())
    requests = pd.DataFrame(log,columns="seed request end epochs back first".split())
    expected = pd.read_csv("docs/phase2-a88-events.csv")
    assert list(zip(requests.seed,requests.request))==list(zip(expected.seed,expected.window))
    t = d.query('arm=="return" and eligible')
    per = t.groupby("seed").agg(turns=("epoch","size"),unique_turns=("epoch","nunique"),
                                  large=("large","sum"),stable=("stable","all"),net=("change","sum")).reset_index()
    criteria = [("eligible_histories",len(per),10),("large_fraction",t.large.mean(),.2),
                ("affected_histories",(per.large>0).sum(),6),("stable",int(t.stable.all()),1)]
    for name in ["keep","return"]:
        h = d[d.arm==name]
        criteria.append((name+"_stable",int(h.stable.all()),1))
        for lag in range(3):
            criteria.append((name+"_net_"+str(lag),h[h.lag==lag].change.sum(),3 if lag==0 else 0))
    gates = pd.DataFrame(criteria,columns=["criterion","observed","required"])
    gates["passed"] = gates.observed>=gates.required
    first = d.merge(requests.query("first")[["seed","request"]],on=["seed","request"])
    pairs = first.pivot(index=["seed","request","epoch","lag","side"],columns="arm",values="after").rename_axis(columns=None)
    pairs["continuous_vs_keep"] = (pairs.continuous>0).astype(int)-(pairs.keep>0).astype(int)
    matched = d.query('eligible and arm!="continuous"').pivot(
        index=["seed","request","epoch","lag","side","before"],columns="arm",values="after"
    ).rename_axis(columns=None).reset_index()
    matched["phase_difference"] = matched.keep-matched["return"]
    matched["sign_difference"] = (matched.keep>0)!=(matched["return"]>0)
    matched["return_large"] = (matched["return"]-matched.before).abs()>=.05
    matched["keep_large"] = (matched.keep-matched.before).abs()>=.05
    state = t.assign(abs_heading=t.heading.abs(),abs_up=t.up.abs(),abs_omega=t.omega.abs(),
                     different_feet=t.contacts>0,abs_delta=t.delta.abs())
    metrics = state.groupby(["lag","large"]).agg(
        n=("seed","size"),yaw=("abs_delta","median"),position=("position","median"),
        heading=("abs_heading","median"),horizontal_velocity_difference=("velocity","median"),
        vertical_angular_velocity=("abs_omega","median"),up=("abs_up","median"),
        changed_contacts=("different_feet","sum")).reset_index()
    return dict(turns=d,requests=requests,histories=per,gates=gates,first=pairs.reset_index(),
                matched=matched,state=metrics)


if __name__=="__main__":
    data = {}
    for seed in SEEDS:
        with np.load(path(91,seed,"forks")) as f:
            data.update({f"{seed}_{k}":v for k,v in f.items()})
    frames = audit(data)
    np.savez_compressed(BASE+"forks.npz",**data)
    for name,v in frames.items():
        v.to_csv(BASE+name+".csv",index=False)
    print(frames["gates"].to_string(index=False))
    d = frames["turns"]
    print(d.groupby(["arm","lag","side","change"]).size().unstack(fill_value=0))
    print(frames["first"].groupby(["lag","continuous_vs_keep"]).size().unstack(fill_value=0))
    print(d.groupby(["arm","lag"]).stable.agg(["sum","size"]))
