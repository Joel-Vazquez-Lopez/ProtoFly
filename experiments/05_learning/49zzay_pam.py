"""49zzay. Measure relay-driven voltage in the direct PAM08 target."""
from importlib import import_module
from pathlib import Path
import numpy as np
import pandas as pd

relay = import_module("49zzax_recurrent")
TARGET = 720575940610569028


class Probe:
    def __init__(self,brain):
        from brian2 import StateMonitor,ms,mV
        self.brain = brain
        self.post,self.pre = brain.index[TARGET],brain.index[relay.ROOT]
        syn = brain.synapses
        a = np.flatnonzero(syn.j[:]==self.post)
        link, = a[syn.i[a]==self.pre]
        self.weight = float(syn.w[link]/mV)
        assert self.weight>0
        np.testing.assert_allclose(syn.delay[:]/ms,1.8)
        self.mon = StateMonitor(brain.neurons,["v","not_refractory"],record=[self.post],when="after_groups")
        brain.net.add(self.mon)
        b = np.flatnonzero(syn.j[:]==self.pre)
        self.cut = b[syn.w_[b]<0]
        self.base = np.array(syn.w_[self.cut]).copy()
        print("direct weight",self.weight,"mV",flush=True)

    def simulate(self,histories,edges,trial,outcome):
        from brian2 import ms,mV
        df = pd.read_csv("docs/49zzw-results.csv",float_precision="round_trip")
        brain = self.brain
        syn = brain.synapses
        for h in histories:
            dest = Path(f"results/exp49zzay_{h}.npz")
            if dest.exists():
                continue
            row, = df[(df.history==h)&(df.offset==0)&df.delivered].itertuples()
            t = row.trial
            signals = []
            for release in (False,True):
                with np.load(f"results/exp49zzw_{h}.npz") as r:
                    edges.trace = r["traces"][t].copy()
                    edges.log.clear()
                    edges.whole.clear()
                    chosen,vector,scores,_,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
                    np.testing.assert_array_equal(edges.whole,r["whole"][2*t:2*t+2])
                    np.testing.assert_allclose(scores,[row.first_score,row.second_score],rtol=0,atol=1e-7)
                    paths = r["trajectories"]
                    np.testing.assert_allclose(path,paths[paths[:,0]==t,2:],rtol=0,atol=1e-7)
                    assert chosen==row.chosen
                start = len(brain.mon.i)
                end_ms = float(brain.net.t/ms)
                np.testing.assert_array_equal(syn.w_[self.cut],self.base)
                try:
                    if release:
                        syn.w_[self.cut] = 0.
                    contact,_ = outcome(pose,goals,vector,row.sugar,False)
                finally:
                    syn.w_[self.cut] = self.base
                assert contact==row.contact
                times = np.rint((brain.mon.t[start:]/ms-end_ms)*10).astype(int)
                cells = np.asarray(brain.mon.i[start:])
                tag = "49zzax" if release else "49zzah"
                with np.load(f"results/exp{tag}_{h}.npz") as ref:
                    for label,mask in [("early",times<1000),("late" if release else "whole",times>=1000)]:
                        counts = np.bincount(cells[mask],minlength=len(brain.index))
                        np.testing.assert_array_equal(counts,ref[label][int(row.arm=="stay")])
                assert not (cells==self.post).any() and np.asarray(self.mon.not_refractory[0,-10000:]).all()
                spikes = times[cells==self.pre]
                assert bool(len(spikes))==release
                signals.append(np.array(self.mon.v[0,-10000:]/mV))
                print(h,release,spikes,flush=True)
            np.savez_compressed(dest,v=signals,spikes=spikes,weight=self.weight)


def measure(h,v,spikes,weight):
    assert v.shape==(2,10000) and v.max()<=-45
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    delta = v[1]-v[0]
    first = int(spikes[0])+19
    np.testing.assert_array_equal(delta[:first],0.)
    direct = np.zeros(10000)
    for spike in spikes:
        t = int(spike)+19
        n = np.arange(1,10001-t)
        direct[t:] += weight*(a**n-b**n)/3
    assert direct[first]>0 and delta[first]>0
    np.testing.assert_allclose(delta[first],direct[first],atol=1e-6,rtol=0)
    return [h,h%2,len(spikes),weight,first/10,delta[first],direct[first],
            *v.mean(1),*v.max(1),*(-45-v.max(1)),delta.mean(),direct.mean(),(delta-direct).mean()]


def report():
    rows,events = [],[]
    for h in range(8):
        with np.load(f"results/exp49zzay_{h}.npz") as r:
            rows.append(measure(h,r["v"],r["spikes"],float(r["weight"])))
            events.extend([h,t/10] for t in r["spikes"])
    data = pd.DataFrame(rows,columns=("history initial spikes weight_mv first_ms observed predicted "
        "base_mean release_mean base_peak release_peak base_gap release_gap delta direct residual").split())
    wins = (data.delta>0).groupby(data.initial).sum()
    print(data.round(5).to_string(index=False))
    print(data.mean(),"wins",wins.to_list(),"sustained",data.delta.mean()>=.1 and wins.sum()>=7 and wins.min()>=3,
          "far",data.release_gap.min()>=1)
    data.to_csv("docs/49zzay-voltage.csv",index=False)
    pd.DataFrame(events,columns=["history","ms"]).to_csv("docs/49zzay-events.csv",index=False)


if __name__=="__main__":
    report()
