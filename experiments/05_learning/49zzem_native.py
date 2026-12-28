"""Measure DPM state and resolve neutral trajectory discrepancies."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter

el = import_module("49zzel_dpm")


class Monitor:
    def __init__(self,brain,roots):
        from brian2 import StateMonitor,ms
        self.ids = np.searchsorted(roots,el.DPM)
        np.testing.assert_array_equal(roots[self.ids],el.DPM)
        self.mon = StateMonitor(brain.neurons,["v","g","not_refractory"],record=self.ids,when="after_groups")
        brain.net.add(self.mon)
        syn = brain.synapses
        np.testing.assert_allclose(syn.delay[:]/ms,1.8)
        np.testing.assert_allclose(self.mon.clock.dt/ms,.1)
        assert brain.neurons.state_updater.method_choice=="linear"
        assert syn.pre.code.strip()=="g += w" and syn.pre.when=="synapses"
        idx = np.flatnonzero(np.isin(syn.j[:],self.ids))
        self.idx = idx[np.asarray(syn.w_[:])[idx]!=0]
        src,dst = (roots[np.asarray(x[:])[self.idx]] for x in [syn.i,syn.j])
        e = pd.read_csv("docs/49zzel-inputs.csv").set_index(["source","target"])
        assert len(e)==len(self.idx)==len(set(zip(src,dst)))
        self.w = e.loc[pd.MultiIndex.from_arrays([src,dst]),"weight"].to_numpy()*.275

    def save(self,brain,baseline,h,dest,end_ms,times,cells):
        from brian2 import ms,mV
        with np.load(f"results/exp{baseline}_{h}.npz") as r:
            np.testing.assert_array_equal(times,r["times"])
            np.testing.assert_array_equal(cells,r["cells"])
        np.testing.assert_allclose(np.asarray(brain.synapses.w_[:])[self.idx]*1000,self.w,rtol=0,atol=1e-8)
        np.testing.assert_allclose(self.mon.t[-10000:]/ms,end_ms+np.arange(10000)*.1,rtol=0,atol=1e-6)
        v = np.asarray(self.mon.v[:,-10000:]/mV)
        g = np.asarray(self.mon.g[:,-10000:]/mV)
        assert self.mon.not_refractory[:,-10000:].all() and (v<=-45).all()
        assert not np.isin(cells,self.ids).any()
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,v=v,g=g,roots=el.DPM)
        tmp.replace(dest)


def schedule():
    return pd.read_csv("docs/49zzea-effects.csv").iloc[:,:4]


def collect():
    v,g = [],[]
    for q in schedule().itertuples():
        with np.load(f"results/exp49zzem_49zz{q.run}_49zz{q.tag}_{q.panel}_{q.history}.npz") as r:
            np.testing.assert_array_equal(r["roots"],el.DPM)
            v.append(r["v"])
            g.append(r["g"])
    return dict(v=np.stack(v),g=np.stack(g))


def trains():
    e = pd.read_csv("docs/49zzel-inputs.csv")
    ids = np.unique(e.source)
    pos = pd.Index(ids).get_indexer(e.source)
    with np.load("docs/49zzel-replay.npz") as f:
        events = np.split(f["events"],np.cumsum(f["lengths"])[:-1])
    for h,root in enumerate(el.DPM):
        w = np.zeros((3,len(ids)))
        mask = e.target.eq(root).to_numpy()
        group = np.where(e.weight>0,0,np.where(e.cell=="APL",1,2))
        assert (group[mask]==1).sum()==1
        w[group[mask],pos[mask]] = e.weight.to_numpy()[mask]*.275
        for i,ev in enumerate(events):
            src,t = ev.T
            use = t<9981
            yield h,i,np.stack([np.bincount(t[use]+18,weights=r[src[use]],minlength=9999) for r in w])


A,B = np.exp(-.1/20),np.exp(-.1/5)
C = (A-B)/3


def response(kicks):
    return lfilter([C],[1,-A-B,A*B],kicks)


def audit(v,g):
    assert v.shape==g.shape==(64,2,10000) and (v<=-45).all() and np.isfinite(g).all()
    labels = schedule()
    neutral = pd.read_csv("docs/49zzel-trials.csv").query("mode=='signed'").set_index(
        ["tag","run","panel","history","root","window"])
    rows,hits = [],[]
    for h,i,kicks in trains():
        label = [*labels.iloc[i],el.DPM[h]]
        for name,start in [("contact",0),("late",999)]:
            x,y = v[i,h,start:]+52,g[i,h,start:]
            t = np.arange(1,len(x))
            z = kicks[:,start:]
            effects = response(z)
            state = x[0]*A**t+y[0]*(A**t-B**t)/3
            pending = np.zeros(len(t))
            if not start:
                pending[:18] = y[1:19]/B-y[:18]
            before = response(pending)
            predicted = effects.sum(0)+state+before
            syn = lfilter([B],[1,-B],z.sum(0)+pending)+y[0]*B**t
            error = max(abs(predicted-x[1:]).max(),abs(syn-y[1:]).max())
            assert error<=1e-6,(label,name,error)
            hit = np.flatnonzero(effects.sum(0)>7)
            ref = neutral.loc[tuple(label+[name])]
            assert bool(hit.size)==ref.crossed
            if hit.size:
                j = hit[0]
                assert t[j]+start==round(10*ref.first_ms)
                hits.append([*label,name,ref.first_ms,effects[:,j].sum()-52,state[j],before[j],x[j+1]-52])
            if start:
                rows.append([*label,error,state.mean(),*effects.mean(1),v[i,h,:1000].max(),v[i,h,1000:].mean(),
                             -45-v[i,h,1000:].max(),contact_error])
            else:
                contact_error = error
    d = pd.DataFrame(rows,columns="tag run panel history root error state positive apl other early mean_mv gap contact_error".split())
    summary = []
    for key,q in d.groupby(["root","tag","run"]):
        c,t = [q[q.panel==p].sort_values("history") for p in ["LB3c","LB3d"]]
        delta = c.mean_mv.to_numpy()-t.mean_mv.to_numpy()
        for direction in [1,-1]:
            win = direction*delta>0
            ok = direction*delta.mean()>=.1 and win.sum()>=7 and min(win[::2].sum(),win[1::2].sum())>=3
            summary.append([*key,direction,delta.mean(),win.sum(),win[::2].sum(),win[1::2].sum(),
                            c.gap.min(),sum(c.gap<=1),ok])
    return d,pd.DataFrame(hits,columns="tag run panel history root window first_ms neutral state pending measured".split()),pd.DataFrame(
        summary,columns="root tag run direction gain wins even odd gap near passed".split())


if __name__=="__main__":
    data = collect()
    d,h,s = audit(**data)
    print(s.to_string(index=False))
    print(h.to_string(index=False))
    print(d.groupby(["root","panel"])[["state","positive","apl","other","mean_mv"]].mean())
    print(d[["error","contact_error"]].max())
    for key,q in [("trials",d),("crossings",h),("summary",s)]:
        q.to_csv("docs/49zzem-"+key+".csv",index=False)
    np.savez_compressed("docs/49zzem-replay.npz",**data)
