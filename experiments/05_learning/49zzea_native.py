"""Measure CB0546 and downstream voltage without changing contacts."""
from importlib import import_module
import numpy as np
import pandas as pd

dz = import_module("49zzdz_cb0546")


def targets():
    paths = pd.read_csv("docs/49zzdy-paths.csv")
    ends = np.unique(paths.loc[paths.joint&(paths.relay==dz.ROOT),"target"])
    assert len(ends)==6
    return np.r_[dz.ROOT,ends]


def all_edges():
    prior = pd.read_csv("docs/49zzdz-edges.csv")[["source","weight"]]
    missing = pd.DataFrame(dict(source=[720575940624724458,720575940624117245],weight=[0,-44]))
    return pd.concat([prior,missing],ignore_index=True)


class Monitor:
    def __init__(self,brain,roots):
        from brian2 import StateMonitor,ms,mV
        self.ids = np.searchsorted(roots,targets())
        np.testing.assert_array_equal(roots[self.ids],targets())
        self.mon = StateMonitor(brain.neurons,["v","g","not_refractory"],record=self.ids,when="after_groups")
        brain.net.add(self.mon)
        syn = brain.synapses
        np.testing.assert_allclose(syn.delay[:]/ms,1.8)
        np.testing.assert_allclose(self.mon.clock.dt/ms,.1)
        np.testing.assert_allclose(brain.DEFAULT_PARAMS["v_th"]/mV,-45)
        assert brain.neurons.state_updater.method_choice=="linear"
        assert syn.pre.code.strip()=="g += w" and syn.pre.when=="synapses"
        e = all_edges().sort_values("source")
        self.extra = brain.index[720575940624117245]
        self.idx = np.flatnonzero(syn.j[:]==self.ids[0])
        src = roots[np.asarray(syn.i[:])[self.idx]]
        self.idx = self.idx[np.argsort(src)]
        np.testing.assert_array_equal(np.sort(src),e.source)
        self.w = e.weight.to_numpy()*.275

    def save(self,brain,baseline,h,dest,end_ms,times,cells):
        from brian2 import ms,mV
        with np.load(f"results/exp{baseline}_{h}.npz") as r:
            np.testing.assert_array_equal(times,r["times"])
            np.testing.assert_array_equal(cells,r["cells"])
        np.testing.assert_allclose(np.asarray(brain.synapses.w_[:])[self.idx]*1000,self.w,rtol=0,atol=1e-8)
        np.testing.assert_allclose(self.mon.t[-10000:]/ms,end_ms+np.arange(10000)*.1,rtol=0,atol=1e-6)
        v = np.asarray(self.mon.v[:,-10000:]/mV)
        g = np.asarray(self.mon.g[0,-10000:]/mV)
        ready = np.asarray(self.mon.not_refractory[:,-10000:])
        assert ready[0,999:].all()
        spikes = (v>-45)&ready
        for j,idx in enumerate(self.ids):
            np.testing.assert_array_equal(np.flatnonzero(spikes[j]),times[cells==idx])
        assert not spikes[0].any()
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,v=v,g=g,spikes=spikes,roots=targets(),extra=times[cells==self.extra])
        tmp.replace(dest)


def collect():
    records,extra = [],[]
    for tag in dz.dx.dk.TAGS:
        for run in dz.dx.dk.RUNS:
            for panel in dz.dx.dk.PANELS:
                for h in range(8):
                    with np.load(f"results/exp49zzea_49zz{run}_49zz{tag}_{panel}_{h}.npz") as r:
                        np.testing.assert_array_equal(r["roots"],targets())
                        extra.append(r["extra"])
                        records.append((r["v"],r["g"],r["spikes"]))
    return dict(v=np.stack([q[0] for q in records]),g=np.stack([q[1] for q in records]),
                spikes=np.stack([q[2] for q in records]),extra=np.concatenate(extra),lengths=np.array(list(map(len,extra))))


def audit(v,g,spikes,extra,lengths):
    assert v.shape==spikes.shape==(64,7,10000) and g.shape==(64,10000)
    assert np.isfinite(v).all() and np.isfinite(g).all() and not spikes[:,0].any()
    reconstruct = import_module("49zzav_balance").reconstruct
    edges = all_edges()
    extra_events = np.split(extra,np.cumsum(lengths)[:-1])
    with np.load("docs/49zzdz-replay.npz") as f:
        events = np.split(f["events"],np.cumsum(f["lengths"])[:-1])
    weight = edges.weight.to_numpy()*.275
    pair = pd.read_csv("docs/49zzdy-paths.csv").query("joint").source.unique()
    group = np.where(weight<0,3,np.where(edges.source==pair[0],0,np.where(edges.source==pair[1],1,2)))
    rows,summary = [],[]
    for i,ev in enumerate(events):
        k,r,p,h = np.unravel_index(i,(2,2,2,8))
        label = [dz.dx.dk.TAGS[k],dz.dx.dk.RUNS[r],dz.dx.dk.PANELS[p],h]
        src,t = ev.T
        t = np.r_[t,extra_events[i]]
        src = np.r_[src,np.full(lengths[i],len(edges)-1,dtype=int)]
        arrival = t+18-999
        keep = (arrival>=0)&(arrival<9000)
        kicks = np.zeros((4,9000))
        np.add.at(kicks,(group[src[keep]],arrival[keep]),weight[src[keep]])
        error,state,kernel = reconstruct(v[i,0,999:],g[i,999:],kicks.sum(0))
        assert error<=1e-6
        impact = kicks@kernel
        np.testing.assert_allclose(state+impact.sum(),v[i,0,1000:].mean()+52,rtol=0,atol=1e-6)
        rows.append([*label,error,state,*impact])
    z = v.reshape(2,2,2,8,7,10000)
    b = spikes.reshape(z.shape)
    for k,tag in enumerate(dz.dx.dk.TAGS):
        for r,run in enumerate(dz.dx.dk.RUNS):
            for j,root in enumerate(targets()):
                a,other = z[k,r,:,:,j,1000:]
                delta = a.mean(1)-other.mean(1)
                peaks = a.max(1)
                early = z[k,r,:,:,j,:1000].max((1,2))
                counts = b[k,r,:,:,j].sum((1,2))
                win = delta>0
                summary.append([tag,run,root,*early,*counts,a.mean(),other.mean(),delta.mean(),win.sum(),
                                win[::2].sum(),win[1::2].sum(),-45-peaks.max(),(peaks>=-46).sum(),
                                delta.mean()>=.1 and win.sum()>=7 and min(win[::2].sum(),win[1::2].sum())>=3])
    return (pd.DataFrame(rows,columns=["tag","run","panel","history","error","state",*map(str,pair),"positive","negative"]),
            pd.DataFrame(summary,columns="tag run root early_c early_d spikes_c spikes_d mean_c mean_d gain n even odd gap near passed".split()))


if __name__=="__main__":
    data = collect()
    d,s = audit(**data)
    print(s[s.root==dz.ROOT].to_string(index=False))
    print(s.groupby("root")[["passed","near","spikes_c","spikes_d"]].sum())
    print(d.groupby(["tag","run","panel"]).mean().to_string())
    print("worst",d.error.max())
    s.to_csv("docs/49zzea-summary.csv",index=False)
    d.to_csv("docs/49zzea-effects.csv",index=False)
    np.savez_compressed("docs/49zzea-replay.npz",**data)
