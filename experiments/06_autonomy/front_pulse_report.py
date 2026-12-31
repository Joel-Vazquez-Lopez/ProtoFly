"""Reproduce the A98 contrasts and gates from the saved replays."""
import numpy as np
import pandas as pd
from front_pulse import SEEDS, schedule, path, BASE, ARMS

LEGS = ["lf","lm","lh","rf","rm","rh"]


def measure(data,seed,ref):
    rows,forces = [],[]
    head = f"{seed}_"
    weight = float(data[head+"weight"])
    assert weight>0
    left,right = [data[head+k+"_peak"] for k in ("lf","rf")]
    np.testing.assert_allclose(left*[-1,1,-1,1,-1,1,1],right,atol=1e-12)
    assert abs(np.linalg.norm(left)-.02)<1e-12
    assert len(set(np.r_[data[head+"lf_index"],data[head+"rf_index"]]))==14
    for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
        key = head+str(i)+"_"
        sham = key+"sham_"
        for k,a,b in [("poses",i,z+1),("control",i,z),("up",50*i-1,50*z)]:
            np.testing.assert_allclose(data[sham+k],ref[k][a:b],rtol=0,atol=1e-7)
        feet0 = data[sham+"feet"]
        np.testing.assert_allclose(feet0,ref["sensor"][50*i:50*z,:,1:4],rtol=0,atol=1e-7)
        p0,c0 = data[sham+"poses"],data[sham+"control"]
        y0 = np.unwrap(p0[:,5])
        base = side*(y0[-1]-y0[0])
        assert data[sham+"up"].min()>=.8
        onset = int(data[key+"onset"])
        assert onset==next((i+t for t,w in enumerate(c0[:,3]) if w),-1)
        exposed = onset>=0
        t = onset-i if exposed else z-i
        for arm in ARMS[:-1]:
            k = key+arm+"_"
            leg,sign = arm.split("_")
            p,c,u,f = [data[k+tag] for tag in ("poses","control","up","feet")]
            assert all(np.isfinite(x).all() for x in (p,c,u,f))
            np.testing.assert_array_equal(p[:t+1],p0[:t+1])
            np.testing.assert_array_equal(u[:50*t+1],data[sham+"up"][:50*t+1])
            np.testing.assert_array_equal(c[:,[0,1,3]],c0[:,[0,1,3]])
            np.testing.assert_array_equal(p[:,1],p0[:,1])
            np.testing.assert_array_equal(f[:,:,2],feet0[:,:,2])
            np.testing.assert_allclose(u[::50],p[:,6],atol=1e-10)
            y = np.unwrap(p[:,5])
            after = side*(y[-1]-y[0])
            first = side*(y[t+1]-y[t]-y0[t+1]+y0[t]) if exposed else 0.
            stable = u.min()>=.8
            rows.append([seed,j,side,arm,leg,sign,onset,exposed,base,after,after-base,first,u.min(),stable,
                         int(stable and after>0)-int(base>0),int(after>0)-int(base>0)])
            if exposed:
                section = slice(t*50,(t+1)*50)
                for ix,name in enumerate(LEGS):
                    a,b = feet0[section,ix,:],f[section,ix,:]
                    np.testing.assert_array_equal(a[0],b[0])
                    forces.append([seed,j,arm,name,name==leg,a[0,0]>0,np.mean(np.abs(b[:,1]-a[:,1]))/weight,
                                   np.mean(b[:,1]-a[:,1])/weight,((a[:,0]>0)!=(b[:,0]>0)).sum()])
    return rows,forces


def audit(data):
    rows,forces = [],[]
    with np.load("docs/phase2-a81-memory.npz") as f:
        for s in SEEDS:
            ref = {k:f[f"{s}_memory_{k}"] for k in ("poses","control","up","sensor")}
            a,b = measure(data,s,ref)
            rows.extend(a)
            forces.extend(b)
    d = pd.DataFrame(rows,columns=("seed epoch side arm leg sign onset exposed sham yaw delta delta50 "
                                   "min_up stable change raw_change").split())
    contacts = pd.DataFrame(forces,columns="seed epoch arm foot manipulated grounded force_abs force_signed contact_ms".split())
    assert len(d)==540 and (d.sham>0).sum()==4*115
    h = d[d.exposed].merge(contacts[contacts.manipulated],on=["seed","epoch","arm"],validate="one_to_one")
    h["absolute"] = h.delta.abs()
    h["early"] = h.delta50.abs()
    h["strong"] = (h.absolute>=.05)&h.stable
    by = h.groupby(["leg","grounded"]).agg(n=("seed","size"),median_abs=("absolute","median"),
         median_early=("early","median"),median_force=("force_abs","median"),changed_ms=("contact_ms","sum"),
         changed_runs=("contact_ms",lambda x:(x>0).sum())).reset_index()
    index = ["seed","epoch","side"]
    p = h.pivot_table(index=index,columns="leg",values="absolute").rename_axis(columns=None)
    p["gap"] = p.rf-p.lf
    med = p.groupby(level="seed").gap.median()
    assert len(med)==16
    samples = [g.gap.to_numpy() for _,g in p.groupby(level="seed")]
    draws = np.random.default_rng(698000).integers(0,16,size=(10000,16))
    interval = np.quantile([np.median(np.concatenate([samples[i] for i in ids])) for ids in draws],[.025,.975])
    gates = [("right_specific","median_ratio",p.rf.median(),1.5*p.lf.median()),
             ("right_specific","paired",p.gap.median(),.005),("right_specific","histories",(med>0).sum(),12),
             ("right_specific","cue_sides",(p.groupby(level="side").gap.median()>0).sum(),2),
             ("right_specific","stable",int(d.stable.all()),1)]
    for leg,g in h.groupby("leg"):
        a = g.groupby(index).strong.any()
        p[leg+"_strong"] = a
        gates.extend([(leg,"strong",a.mean(),.2),(leg,"histories",a.groupby(level="seed").any().sum(),8),
                      (leg,"stable",int(g.stable.all()),1)])
    for arm,g in d.groupby("arm"):
        gates.extend([(arm,"net",g.change.sum(),3),(arm,"left",g[g.side==1].change.sum(),0),
                      (arm,"right",g[g.side==-1].change.sum(),0),(arm,"stable",int(g.stable.all()),1)])
    criteria = pd.DataFrame(gates,columns=["test","criterion","observed","threshold"])
    criteria["passed"] = criteria.observed>=criteria.threshold
    return dict(turns=d,contacts=contacts,grounded=by,paired=p.reset_index(),histories=med.reset_index(),
                interval=pd.DataFrame([dict(median=p.gap.median(),lower=interval[0],upper=interval[1])]),gates=criteria)


if __name__=="__main__":
    data = {}
    for seed in SEEDS:
        with np.load(path(98,seed,"front")) as f:
            data.update({f"{seed}_{k}":x for k,x in f.items()})
    frames = audit(data)
    np.savez_compressed(BASE+"forks.npz",**data)
    for name,d in frames.items():
        d.to_csv(BASE+name+".csv",index=False)
    for k in ["gates","grounded","interval"]:
        print(frames[k].to_string(index=False))
    print(frames["turns"].groupby(["arm","side","change"]).size().unstack(fill_value=0))
