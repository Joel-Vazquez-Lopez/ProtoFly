"""Diagnostic live gain of two CB0542 inputs to CB0546."""
from importlib import import_module

import numpy as np
import pandas as pd

ee = import_module("49zzee_gain")
ea = ee.ea


class Monitor(ea.Monitor):
    def amplify(self,brain):
        from brian2 import ms
        s = brain.synapses
        e = ea.all_edges().sort_values("source")
        keys = self.idx[e.source.isin(ee.PAIR).to_numpy()]
        old = np.asarray(s.w_[:])[keys].copy()
        np.testing.assert_allclose(old*1000,np.array([11,7])*.275)
        brain.net.run(99.9*ms)
        try:
            s.w_[keys] = 8*old
            np.testing.assert_array_equal(np.asarray(s.w_[:])[keys],8*old)
            brain.net.run(.1*ms)
            offset = len(brain.mon.i)
            brain.net.run(900*ms)
        finally:
            s.w_[keys] = old
        np.testing.assert_array_equal(np.asarray(s.w_[:])[keys],old)
        return offset

    def save(self,brain,baseline,h,dest,end_ms,times,cells):
        from brian2 import ms,mV
        seed,tag,panel = baseline.split("_")
        run,tag = seed[-2:],tag[-2:]
        expected = pd.read_csv("docs/49zzee-trials.csv")
        q = expected[(expected.side=="both")&(expected.gain==8)&(expected.tag==tag)&
                     (expected.run==run)&(expected.panel==panel)&(expected.history==h)].iloc[0]
        stop = int(round(10*q.first_ms)) if q.crossed else 10000
        with np.load(f"results/exp{baseline}_{h}.npz") as r:
            m = r["times"]<stop
            np.testing.assert_array_equal(times[times<stop],r["times"][m])
            np.testing.assert_array_equal(cells[times<stop],r["cells"][m])
        np.testing.assert_allclose(np.asarray(brain.synapses.w_[:])[self.idx]*1000,self.w,rtol=0,atol=1e-8)
        np.testing.assert_allclose(self.mon.t[-10000:]/ms,end_ms+np.arange(10000)*.1,rtol=0,atol=1e-6)
        v = np.asarray(self.mon.v[:,-10000:]/mV)
        spikes = (v>-45)&np.asarray(self.mon.not_refractory[:,-10000:])
        for j,idx in enumerate(self.ids):
            np.testing.assert_array_equal(np.flatnonzero(spikes[j]),times[cells==idx])
        actual = np.flatnonzero(spikes[0])
        assert (actual[0] if actual.size else 10000)==stop
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,v=v,spikes=spikes,times=times,cells=cells,feeding=self.feeding)
        tmp.replace(dest)


def schedule():
    d = pd.read_csv("docs/49zzee-trials.csv")
    return d[(d.side=="both")&(d.gain==8)].reset_index(drop=True)


def collect():
    with np.load("results/exp49j.npz") as f:
        roots = f["roots"]
    pam = pd.read_csv("docs/49zzbp-pam.csv").drop_duplicates("root")
    pi = np.searchsorted(roots,pam.root)
    np.testing.assert_array_equal(roots[pi],pam.root)
    voltage,spikes,counts,feeding = [],[],[],[]
    for q in schedule().itertuples():
        name = f"49zz{q.run}_49zz{q.tag}_{q.panel}_{q.history}"
        with np.load(f"results/exp49zzef_{name}.npz") as r:
            voltage.append(r["v"])
            spikes.append(r["spikes"])
            feeding.append(r["feeding"])
            counts.append(np.bincount(r["cells"][r["times"]>=1000],minlength=len(roots))[pi])
    return dict(v=np.stack(voltage),spikes=np.stack(spikes),counts=np.stack(counts),feeding=np.array(feeding))


def audit(v,spikes,counts,feeding):
    assert v.shape==spikes.shape==(64,7,10000) and np.isfinite(v).all()
    assert counts.shape==(64,307) and not spikes[:,:,:1000].any()
    pam = pd.read_csv("docs/49zzbp-pam.csv").drop_duplicates("root")
    targets = ea.targets()
    n = spikes.sum(2)
    np.testing.assert_array_equal(n[:,1:],counts[:,pd.Index(pam.root).get_indexer(targets[1:])])
    with np.load("docs/49zzea-replay.npz") as f:
        native = f["v"]
    with np.load("docs/49zzdz-replay.npz") as f:
        events = np.split(f["events"],np.cumsum(f["lengths"])[:-1])
    edges = ea.all_edges()
    ids = pd.Index(edges.source).get_indexer(ee.PAIR)
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    d = schedule()
    errors = []
    for i,ev in enumerate(events):
        hit = np.flatnonzero(spikes[i,0])
        stop = hit[0] if hit.size else 9999
        assert bool(hit.size)==d.crossed[i]
        if hit.size:
            assert stop==round(10*d.first_ms[i])
        kick = np.zeros(9000)
        for key in ids:
            t = ev[ev[:,0]==key,1]+18-999
            np.add.at(kick,t[(t>=0)&(t<9000)],edges.weight.iloc[key]*.275*7)
        expected = native[i,0].copy()
        expected[1000:] += ee.lfilter([(a-b)/3],[1,-a-b,a*b],kick)
        errors.append(abs(expected[:stop+1]-v[i,0,:stop+1]).max())
    assert max(errors)<=1e-6
    d["error"],d["feeding"] = errors,feeding
    for side in ["left","right"]:
        d[side] = counts[:,pam.side.eq(side).to_numpy()].sum(1)
    groups = list(map(str,targets))+["pooled"]
    d[groups] = np.column_stack([n,n[:,1:].sum(1)])
    means = v[:,:,1000:].mean(2)
    rows = []
    def reliable(z):
        return z.sum()>=7 and min(z[::2].sum(),z[1::2].sum())>=3
    for (tag,run),g in d.groupby(["tag","run"]):
        c,t = [g[g.panel==panel].sort_values("history").index for panel in ["LB3c","LB3d"]]
        for j,key in enumerate(groups):
            x,y = d.loc[c,key].to_numpy(),d.loc[t,key].to_numpy()
            delta = means[c,j]-means[t,j] if j<7 else np.full(8,np.nan)
            rows.append([tag,run,key,x.sum(),y.sum(),sum(x>0),sum(y>0),reliable(x>0) and reliable(y==0),
                         delta.mean(),sum(delta>0),delta.mean()>=.1 and reliable(delta>0)])
    return d,pd.DataFrame(rows,columns="tag run group c d hits false_hits passed gain wins voltage_pass".split())


if __name__=="__main__":
    data = collect()
    d,s = audit(**data)
    print(s.to_string(index=False))
    print(d.groupby(["tag","run","panel"])[["left","right","feeding"]].sum())
    print(d.error.max())
    np.savez_compressed("docs/49zzef-replay.npz",**data)
    d.to_csv("docs/49zzef-trials.csv",index=False)
    s.to_csv("docs/49zzef-summary.csv",index=False)
