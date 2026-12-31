"""Audit restored states, compare native arms against A81/A83, score phase interventions."""
import sys
import pandas as pd
import numpy as np
from phase_fork import panel, path


def audit(data):
    cases = panel()
    rows = []
    for source in [81,83]:
        with np.load(f"docs/phase2-a{source}-memory.npz") as archive:
            for seed,h in cases.groupby("seed"):
                ref = {k:archive[f"{seed}_memory_{k}"] for k in ("poses","control","up","sensor")}
                for r in h.itertuples():
                    i,z = r.start,r.end
                    prefix = f"{seed}_{source}_{i}_"
                    def get(arm,key):
                        return data[prefix+arm+"_"+key]
                    for key in ["state","contacts","controller"]:
                        np.testing.assert_array_equal(get("shift",key),get("native",key))
                    for key in ["poses","control"]:
                        end = z+int(key=="poses")
                        np.testing.assert_allclose(get("native",key),ref[key][i:end],atol=1e-7,rtol=0)
                    np.testing.assert_allclose(get("native","up"),ref["up"][50*i-1:50*z],atol=1e-7,rtol=0)
                    np.testing.assert_array_equal(get("native","ground"),ref["sensor"][50*i:50*z,:,1])
                    np.testing.assert_array_equal(get("native","poses")[0],get("shift","poses")[0])
                    np.testing.assert_array_equal(get("native","control")[:,[0,1,3]],get("shift","control")[:,[0,1,3]])
                    np.testing.assert_array_equal(get("native","poses")[:,1],get("shift","poses")[:,1])
                    a = dict(seed=seed,epoch=r.epoch,side=r.side,source=source,prior_change=r.change)
                    for arm in ["native","shift"]:
                        c = get(arm,"control")
                        p = get(arm,"poses")
                        up = get(arm,"up")
                        y = r.side*np.diff(np.unwrap(p[:,5])).sum()
                        if arm=="native":
                            expected = r.signed_yaw_memory if source==81 else r.signed_yaw_extra
                            assert abs(y-expected)<1e-7
                        assert np.isfinite(p).all() and np.isfinite(up).all()
                        np.testing.assert_allclose(up[::50],p[:,6],atol=1e-9)
                        walk = np.flatnonzero(c[:,3])
                        jump = get(arm,"jump")[walk[0]] if len(walk) else 0.
                        contact = (get(arm,"ground")>0).sum(axis=1)
                        for name,x in dict(yaw=y,correct=y>0,robust=y>=.05,stable=up.min()>=.8,
                                           minimum=up.min(),first=jump,peak=c[:,2].max(),
                                           mean_contacts=contact.mean(),air_ms=(contact==0).sum()).items():
                            a[arm+"_"+name] = x
                    rows.append(a)
    d = pd.DataFrame(rows)
    d["loss"] = d.native_correct & (~d.shift_correct | ~d.shift_stable)
    d["gain"] = ~d.native_correct & d.shift_correct & d.shift_stable
    d["fall"] = d.native_stable & ~d.shift_stable
    assert len(d)==86 and d.native_stable.all()
    key = ["seed","epoch","side"]
    f = d[d.prior_change==-1]
    a,b = (f[f.source==src].set_index(key) for src in [81,83])
    q = pd.DataFrame(dict(induced=~a.shift_correct,rescued=b.gain))
    q["both"] = q.induced & q.rescued
    assert len(q)==6
    lost = d.query("source==83 and prior_change==0 and native_correct")
    assert len(lost)==33
    stats = [("rescued",q.rescued.sum(),4),("induced",q.induced.sum(),4),("both",q.both.sum(),3),
             ("falls",d.fall.sum(),0),("retained_losses",lost.loss.sum(),3)]
    gates = pd.DataFrame(stats,columns=["criterion","observed","threshold"])
    gates["passed"] = [x>=t if j<3 else x<=t for j,(_,x,t) in enumerate(stats)]
    return dict(turns=d,reciprocal=q.reset_index(),gates=gates)


def publish(exp):
    base = f"docs/phase2-a{exp}-"
    data = {}
    for seed in panel().seed.unique():
        for src in [81,83]:
            with np.load(path(exp,seed,src)) as f:
                data.update({f"{seed}_{src}_{k}":v for k,v in f.items()})
    frames = audit(data)
    np.savez_compressed(base+"forks.npz",**data)
    for name,d in frames.items():
        d.to_csv(base+name+".csv",index=False)
    d = frames["turns"]
    print(frames["gates"].to_string(index=False))
    print(frames["reciprocal"].to_string(index=False))
    print(d.groupby(["source","side"])[["native_correct","shift_correct","native_robust","shift_robust","loss","gain","fall"]].sum().to_string())
    print(d.groupby("source")[["native_first","shift_first","native_peak","shift_peak","shift_minimum"]].agg(["median","min","max"]).to_string())


if __name__=="__main__":
    publish(int(sys.argv[1]))
