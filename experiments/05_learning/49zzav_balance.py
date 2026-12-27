"""49zzav. Passive approach recording and linear synaptic decomposition."""
from pathlib import Path
import numpy as np
import pandas as pd


class Balance:
    def __init__(self,brain,roots,apl=False,relay=False):
        from brian2 import StateMonitor,ms,mV
        self.brain = brain
        self.ids = np.searchsorted(roots,pd.read_csv("docs/49zzas-summary.csv").root)
        self.late = apl or relay
        self.series = "49zzbh" if relay else "49zzbe"
        if relay:
            selected = pd.read_csv("docs/49zzbg-summary.csv").query("passed").sort_values("mid")
            assert len(selected)==selected.mid.nunique()==7
            self.ids = np.searchsorted(roots,selected.mid)
            np.testing.assert_array_equal(roots[self.ids],selected.mid)
        if apl:
            selected = pd.read_csv("docs/49zzbd-inputs.csv").query("dominant and label == 'APL'").sort_values("source")
            assert len(selected)==selected.source.nunique()==163
            self.ids = np.searchsorted(roots,selected.source)
            np.testing.assert_array_equal(roots[self.ids],selected.source)
        self.mon = StateMonitor(brain.neurons,["v","g","not_refractory"],record=self.ids,when="after_groups")
        brain.net.add(self.mon)
        syn = brain.synapses
        assert brain.neurons.state_updater.method_choice=="linear"
        assert syn.pre.when=="synapses" and syn.pre.code.strip()=="g += w"
        np.testing.assert_allclose(syn.delay[:]/ms,1.8)
        np.testing.assert_allclose(self.mon.clock.dt/ms,.1)
        p = brain.DEFAULT_PARAMS
        np.testing.assert_allclose([p["v_0"]/mV,p["v_th"]/mV,p["tau"]/ms,p["t_mbr"]/ms],[-52,-45,5,20])
        self.edges = np.flatnonzero(np.isin(syn.j[:],self.ids))
        self.pre = np.array(syn.i[:])[self.edges]
        post = np.array(syn.j[:])[self.edges]
        self.w = np.array(syn.w_[:])[self.edges]*1000
        c = brain.circ.iloc[self.edges]
        np.testing.assert_allclose(self.w,c.sign*c.syn_count*.275)
        ann = brain.ann.set_index("root_id").reindex(roots[self.pre])
        self.meta = dict(root=roots[self.ids],source=roots[self.pre],target=roots[post],w=self.w,
                         cell=ann.cell_type.fillna("unknown").to_numpy(dtype=str),
                         side=ann.side.fillna("unknown").to_numpy(dtype=str))

        if apl:
            self.meta["apl"] = selected.input_root.to_numpy()

    def simulate(self,histories,edges,trial,outcome=None):
        from brian2 import ms,mV
        df = pd.read_csv("docs/49zzw-results.csv",float_precision="round_trip")
        for h,arm in [(h,a) for h in histories for a in (["move","stay"] if outcome else ["move"])]:
            tag = f"49zzaw_{h}_{arm}" if outcome else f"49zzav_{h}"
            if self.late:
                tag = f"{self.series}_{h}_{arm}"
            dest = Path(f"results/exp{tag}.npz")
            if dest.exists():
                continue
            row, = df[(df.history==h)&(df.arm==arm)&(df.offset==0)].itertuples()
            t = row.trial
            with np.load(f"results/exp49zzw_{h}.npz") as r:
                edges.trace = r["traces"][t].copy()
                edges.log.clear()
                edges.whole.clear()
                chosen,vector,scores,_,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
                assert chosen==row.chosen
                np.testing.assert_allclose(scores,[row.first_score,row.second_score],rtol=0,atol=1e-7)
                np.testing.assert_array_equal(edges.whole,r["whole"][2*t:2*t+2])
                paths = r["trajectories"]
                np.testing.assert_allclose(path,paths[paths[:,0]==t,2:],rtol=0,atol=1e-7)
            np.testing.assert_array_equal(np.array(self.brain.synapses.w_[:])[self.edges]*1000,self.w)
            n = 9001 if self.late else 12001 if outcome else 2001
            if outcome:
                start = len(self.brain.mon.i)
                end_ms = float(self.brain.net.t/ms)
                result = outcome(pose,goals,vector,row.sugar,False)
                assert result==(row.contact,row.mn9)
                times = np.rint((self.brain.mon.t[start:]/ms-end_ms)*10).astype(int)
                cells = np.asarray(self.brain.mon.i[start:])
                with np.load(f"results/exp49zzah_{h}.npz") as r:
                    for label,mask in [("early",times<1000),("whole",times>=1000)]:
                        counts = np.bincount(cells[mask],minlength=len(self.brain.index))
                        np.testing.assert_array_equal(counts,r[label][int(arm=="stay")])
            v = np.asarray(self.mon.v[:,-n:]/mV)
            g = np.asarray(self.mon.g[:,-n:]/mV)
            ready = np.asarray(self.mon.not_refractory[:,-n:])
            if self.late:
                np.testing.assert_allclose(self.mon.t[-n:]/ms,end_ms+99.9+np.arange(n)/10,rtol=0,atol=1e-7)
            else:
                with np.load(f"results/exp49zzau_{h}.npz") as ref:
                    np.testing.assert_array_equal(ref["roots"],self.meta["root"])
                    np.testing.assert_array_equal(v[:,1:],ref["v"][int(arm=="stay"),:,:n-1])
            first = round(float(self.mon.t[-n]/ms)*10)
            # A spike at step t modifies g after integration at t+18.
            arrivals = np.rint(np.asarray(self.brain.mon.t/ms)*10).astype(int)+18-first
            ids = np.asarray(self.brain.mon.i)
            keep = (arrivals>=0)&(arrivals<n-1)&np.isin(ids,self.pre)
            roots = np.array(sorted(self.brain.index))
            np.savez_compressed(dest,v=v,g=g,ready=ready,arrivals=arrivals[keep],
                                spikes=roots[ids[keep]],**self.meta)
            print(h,"verified",keep.sum(),flush=True)


def reconstruct(v,g,events):
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    c = (a-b)/3
    x,y = v[0]+52,g[0]
    err = 0.
    for i,kick in enumerate(events,1):
        x,y = a*x+c*(y+kick),b*(y+kick)
        err = max(err,abs(x-52-v[i]),abs(y-g[i]))
    # Mean voltage effect of a unit kick with n integration steps left.
    n = np.arange(len(events),0,-1)
    kernel = (a*(1-a**n)/(1-a)-b*(1-b**n)/(1-b))/(3*len(events))
    initial = (v[0]+52)*a*(1-a**len(events))/((1-a)*len(events))+g[0]*kernel[0]
    return err,initial,kernel


def report():
    nodes = pd.read_csv("docs/49zzas-summary.csv")
    observations,parts = [],[]
    for h in range(8):
        with np.load(f"results/exp49zzav_{h}.npz") as r:
            data = dict(r)
        np.testing.assert_array_equal(data["root"],nodes.root)
        per_source = {s:data["arrivals"][data["spikes"]==s] for s in np.unique(data["spikes"])}
        for j,node in enumerate(nodes.itertuples()):
            v,g = data["v"][j],data["g"][j]
            status = "active" if not data["ready"][j].all() or v.max()>-45 else "ok"
            ids = np.flatnonzero(data["target"]==node.root)
            assert len(np.unique(data["source"][ids]))==len(ids)
            incoming = np.zeros(2000)
            for i in ids:
                np.add.at(incoming,per_source.get(data["source"][i],[]),data["w"][i])
            err,initial,kernel = reconstruct(v,g,incoming)
            if status=="ok" and err>1e-6:
                status = "mismatch"
            observations.append([h,node.root,node.cell,node.side,node.signature,v[1:].mean(),
                                 status,err if status!="active" else np.nan,initial if status=="ok" else np.nan])
            if status!="ok":
                continue
            for i in ids:
                s = data["source"][i]
                times = per_source.get(s,[])
                value = kernel[times].sum()*data["w"][i]
                parts.append([h,node.root,s,data["cell"][i],data["side"][i],len(times),data["w"][i],value])
    df = pd.DataFrame(observations,columns="history root cell side selected mean_v status error initial".split())
    effects = pd.DataFrame(parts,columns="history root source cell side events weight contribution".split())
    bad = df.loc[df.status!="ok","root"].unique()
    effects = effects[~effects.root.isin(bad)].copy()
    df.loc[df.root.isin(bad),"initial"] = np.nan
    print(df.groupby(["cell","side","status"]).error.agg(["size","max"]))
    if effects.empty:
        raise ValueError("No reconstructed cells")
    effects["positive"] = effects.contribution.clip(lower=0)
    effects["negative"] = effects.contribution.clip(upper=0)
    keys = ["history","root"]
    totals = effects.groupby(keys)[["positive","negative"]].sum()
    effects["share"] = effects.negative/effects.groupby(keys).negative.transform("sum")
    df = df.join(totals,on=keys)
    df["net"] = df.positive+df.negative
    valid = df.dropna(subset=["initial"])
    np.testing.assert_allclose(valid.initial+valid.net,valid.mean_v+52,atol=1e-6,rtol=0)
    sources = effects[effects.weight<0].copy()
    sources["half"] = sources.share>=.5
    ranks = sources.groupby(["root","source","cell","side"]).agg(
        mean=("contribution","mean"),share=("share","mean"),dominant_pairs=("half","sum")).reset_index()
    top = ranks.sort_values(["root","mean","source"]).groupby("root").head(5)
    df["strong"] = df.net<=-2
    print(df[df.selected].groupby(["cell","side"]).agg(
        initial=("initial","mean"),positive=("positive","mean"),negative=("negative","mean"),
        net=("net","mean"),wins=("strong","sum")).round(4))
    print(top.groupby("root").head(1).to_string(index=False))
    df.to_csv("docs/49zzav-balance.csv",index=False)
    top.to_csv("docs/49zzav-sources.csv",index=False)
    effects[effects.events>0].to_csv("docs/49zzav-inputs.csv",index=False)


if __name__=="__main__":
    report()
