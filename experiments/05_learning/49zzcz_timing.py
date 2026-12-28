"""Timed decomposition of native CB0631 input during paired taste contacts."""
from importlib import import_module
import numpy as np
import pandas as pd

ROOT = 720575940638663221
GROUPS = dict(cb_left=720575940625867056,cb_right=720575940631349335,
              an=720575940655014049,lh_left=720575940608252082,lh_right=720575940640031360)


class Timing:
    def __init__(self,brain,roots):
        from brian2 import StateMonitor,ms,mV
        self.brain = brain
        self.roots = roots
        self.idx = brain.index[ROOT]
        assert roots[self.idx]==ROOT
        self.mon = StateMonitor(brain.neurons,["v","g","not_refractory"],
                                record=[self.idx],when="after_groups")
        brain.net.add(self.mon)
        syn = brain.synapses
        assert brain.neurons.state_updater.method_choice=="linear"
        assert syn.pre.when=="synapses" and syn.pre.code.strip()=="g += w"
        np.testing.assert_allclose(syn.delay[:]/ms,1.8)
        np.testing.assert_allclose(self.mon.clock.dt/ms,.1)
        p = brain.DEFAULT_PARAMS
        np.testing.assert_allclose([p["v_0"]/mV,p["v_th"]/mV,p["tau"]/ms,p["t_mbr"]/ms],[-52,-45,5,20])
        self.edges = np.flatnonzero(syn.j[:]==self.idx)
        self.pre = np.asarray(syn.i[:])[self.edges]
        assert set(GROUPS.values())<=set(roots[self.pre])

    def record(self,tag,h,end_ms):
        from brian2 import ms,mV
        mon = self.mon
        np.testing.assert_allclose(mon.t[-9001:]/ms,end_ms+99.9+np.arange(9001)/10,rtol=0,atol=1e-7)
        v = np.asarray(mon.v[0,-9001:]/mV)
        g = np.asarray(mon.g[0,-9001:]/mV)
        assert np.asarray(mon.not_refractory[0,-9001:]).all()
        with np.load(f"results/exp49zzcy_{tag}_{h}.npz") as r:
            assert r["roots"][0]==ROOT
            np.testing.assert_array_equal(v[1:],r["v"][0,0,1000:])
        first = round(float(mon.t[-9001]/ms)*10)
        arrivals = np.rint(np.asarray(self.brain.mon.t/ms)*10).astype(int)+18-first
        ids = np.asarray(self.brain.mon.i)
        keep = (arrivals>=0)&(arrivals<9000)&np.isin(ids,self.pre)
        weights = np.asarray(self.brain.synapses.w_[:])[self.edges]*1000
        return dict(v=v,g=g,source=self.roots[self.pre],weights=weights,
                    spikes=self.roots[ids[keep]],arrivals=arrivals[keep])


def windows():
    for tag in ["bp","bs"]:
        for panel in ["LB3c","LB3d"]:
            for h in range(8):
                yield tag,panel,h


def collect():
    data = {}
    for i,(tag,panel,h) in enumerate(windows()):
        with np.load(f"results/exp49zzcz_49zz{tag}_{panel}_{h}.npz") as r:
            for k in r.files:
                data[f"{i}_{k}"] = r[k]
    return data


def kicks(r):
    assert len(np.unique(r["source"]))==len(r["source"])
    weights = pd.Series(r["weights"],index=r["source"])
    t = r["arrivals"]
    assert t.min()>=0 and t.max()<9000
    values = weights.loc[r["spikes"]].to_numpy()
    idx = np.full(len(t),len(GROUPS))
    for j,key in enumerate(GROUPS.values()):
        idx[r["spikes"]==key] = j
    z = np.zeros((len(GROUPS)+1,9000))
    np.add.at(z,(idx,t),values)
    return z


def audit(data):
    reconstruct = import_module("49zzav_balance").reconstruct
    with np.load("docs/49zzcy-replay.npz") as f:
        ref = f["v"][:,0,1000:]
    rows = []
    for i,(tag,panel,h) in enumerate(windows()):
        r = {k:data[f"{i}_{k}"] for k in ["v","g","source","weights","arrivals","spikes"]}
        v,g = r["v"],r["g"]
        np.testing.assert_array_equal(v[1:],ref[i])
        z = kicks(r)
        error,state,kernel = reconstruct(v,g,z.sum(0))
        assert error<=1e-6 and np.isfinite(g).all()
        impact = z@kernel
        np.testing.assert_allclose(state+impact.sum(),v[1:].mean()+52,rtol=0,atol=1e-6)
        row = dict(tag=tag,panel=panel,history=h,error=error,state=state,mean=v[1:].mean())
        row.update(zip([*GROUPS,"remaining"],impact))
        for j,key in enumerate(GROUPS):
            t = np.flatnonzero(z[j])
            row[key+"_ms"] = 99.9+t[0]/10 if len(t) else np.nan
        rows.append(row)
    d = pd.DataFrame(rows)
    d["detectors"] = d.cb_left+d.cb_right
    d["combined"] = d.detectors+d.an
    summary = []
    for tag,g in d.groupby("tag"):
        a,b = [g[g.panel==s].set_index("history") for s in ["LB3c","LB3d"]]
        for col in ["state",*GROUPS,"remaining","detectors","combined","mean"]:
            delta = a[col]-b[col]
            pos = delta.to_numpy()>0
            even,odd = pos[::2].sum(),pos[1::2].sum()
            summary.append([tag,col,delta.mean(),pos.sum(),even,odd,
                            delta.mean()>=.1 and pos.sum()>=7 and min(even,odd)>=3])
    return d,pd.DataFrame(summary,columns="tag component mean positive even odd passed".split())


if __name__=="__main__":
    data = collect()
    d,s = audit(data)
    print(s.to_string(index=False))
    print("worst",d.error.max())
    print(d.groupby(["tag","panel"])[[k+"_ms" for k in GROUPS]].agg(["median","count"]).to_string())
    d.to_csv("docs/49zzcz-windows.csv",index=False)
    s.to_csv("docs/49zzcz-summary.csv",index=False)
    np.savez_compressed("docs/49zzcz-replay.npz",**data)
