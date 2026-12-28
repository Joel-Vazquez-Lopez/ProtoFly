"""49zzah. Passive PAM recording during paired physical contacts."""
from pathlib import Path
import numpy as np
import pandas as pd


class RewardMonitor:
    def __init__(self,brain,roots,relays=False,relay_voltage=False,relay_timing=False,pam_events=False,contact_noise=False,before_events=False,odour_drive=None,terminal_cut=False,boundary_voltage=False,relay_gain=False,dpm_voltage=False):
        from brian2 import StateMonitor,ms,mV
        self.brain = brain
        self.terminal_cut = terminal_cut
        self.gain = relay_gain
        self.boundary = None
        if boundary_voltage:
            from importlib import import_module
            module = "49zzem_native" if dpm_voltage else "49zzef_live" if relay_gain else "49zzea_native"
            self.series = module.split("_")[0]
            self.boundary = import_module(module).Monitor(brain,roots)
        self.odour_drive = odour_drive
        self.withdrawal = None
        if odour_drive not in (None,"on","off"):
            from importlib import import_module
            self.withdrawal = import_module("49zzdr_refractory").Control(brain,roots,odour_drive)
        self.pam_events = pam_events
        self.before_events = before_events
        self.contact_noise = contact_noise
        self.timing = None
        if relay_timing:
            from importlib import import_module
            self.timing = import_module("49zzcz_timing").Timing(brain,roots)
        self.relay_voltage = relay_voltage
        relays = relays or relay_voltage
        self.relays = relays
        if relays:
            selected = (np.array([720575940638663221,720575940616882757]) if relay_voltage
                        else pd.read_csv("docs/49zzar-summary.csv").root.to_numpy())
            self.ids = np.searchsorted(roots,selected)
            np.testing.assert_array_equal(roots[self.ids],selected)
        else:
            self.ids = brain.idx(brain.ann.cell_type.astype(str).str.startswith("PAM"))
        self.roots = roots[self.ids]
        self.side = brain.ann.set_index("root_id").side.loc[self.roots].fillna("unknown").astype(str).to_numpy(dtype=str)
        self.types = brain.typ.loc[self.roots].to_numpy(dtype=str)
        self.threshold = float(brain.DEFAULT_PARAMS["v_th"]/mV)
        self.monitor = StateMonitor(brain.neurons,["v","not_refractory"] if relays else "v",
                                    record=self.ids,when="after_groups",dt=(.1 if relays else 1)*ms)
        brain.net.add(self.monitor)
        print("relays" if relays else "PAM",len(self.ids),np.unique(self.side,return_counts=True),flush=True)

    def simulate(self,histories,edges,trial,outcome,check=False,baseline=False,bilateral=False,subtype=None,repeat=False,pair_cut=False,subsets=False):
        from brian2 import mV,ms
        cohort = "49zzam" if repeat else "49zzw"
        df = pd.read_csv(f"docs/{cohort}-results.csv",float_precision="round_trip")
        for h in (range(8) if subtype else histories):
            tag = "49zzau" if baseline else "49zzas" if self.relays else "49zzaj" if check else "49zzah"
            if bilateral:
                tag = "49zzbn" if not subtype else f"49zzbp_{subtype}"
            if repeat:
                tag = f"49zzbs_{subtype}"
            if pair_cut:
                tag = f"49zzbu_{subtype}"
            if subsets:
                tag = f"49zzbv_{subtype}"
            original_tag = tag if self.relay_voltage else "49zzah"
            if self.relay_voltage:
                tag = ("49zzcz_" if self.timing else "49zzcy_")+tag
            if self.pam_events:
                original_tag = tag
                tag = ("49zzdj_" if self.contact_noise else "49zzdn_" if self.before_events else "49zzdh_")+tag
            if self.odour_drive:
                original_tag = tag
                series = "dq" if self.withdrawal is None else "dr" if self.odour_drive=="restored" else "ds"
                if self.odour_drive in ("cold","interrupt","corrected"):
                    series = "dt" if self.odour_drive=="cold" else ("dv" if self.odour_drive=="interrupt" else "ed")
                tag = f"49zz{series}_{self.odour_drive}_{tag}"
            if self.terminal_cut:
                original_tag = tag
                tag = "49zzdw_"+tag
            if self.boundary is not None:
                baseline_tag = tag
                tag = self.series+"_"+tag
            dest = Path(f"results/exp{tag}_{h}.npz")
            if dest.exists():
                continue
            rows = df[(df.history==h)&(df.offset==0)]
            if check:
                rows = df[(df.history==h)&df.episode.isin([2,5])]
                assert rows.episode.tolist()==[2,5] and rows.delivered.tolist()==[True,False]
            else:
                assert rows.arm.tolist()==["move","stay"] and rows.delivered.sum()==1
            if subtype:
                rows = rows[rows.delivered]
                assert len(rows)==1 and rows.episode.iloc[0]!=5
            signals,early,whole = [],[],[]
            feeding = []
            with np.load(f"results/exp{cohort}_{h}.npz") as r:
                for row in rows.itertuples():
                    t = row.trial
                    edges.trace = r["traces"][t].copy()
                    edges.log.clear()
                    edges.whole.clear()
                    if self.odour_drive in ("cold","interrupt","corrected"):
                        cold_count = self.withdrawal.cold_start(self.brain,edges,row.seed)
                    chosen,vector,scores,_,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
                    np.testing.assert_array_equal(edges.whole,r["whole"][2*t:2*t+2])
                    np.testing.assert_allclose(scores,[row.first_score,row.second_score],rtol=0,atol=1e-7)
                    paths = r["trajectories"]
                    np.testing.assert_allclose(path,paths[paths[:,0]==t,2:],rtol=0,atol=1e-7)
                    assert chosen==row.chosen
                    start = len(self.brain.mon.i)
                    end_ms = float(self.brain.net.t/ms)
                    if self.contact_noise:
                        from brian2 import seed
                        from importlib import import_module
                        schedule = import_module("49zzdj_noise").schedule().set_index(["tag","history"])
                        contact_seed = int(schedule.loc[("bs" if repeat else "bp",h),"seed"])
                        before = np.bincount(np.asarray(self.brain.mon.i),minlength=len(self.brain.index))
                        seed(contact_seed)
                    if self.terminal_cut:
                        from importlib import import_module
                        with import_module("49zzdw_terminals").disconnect(self.brain,original_tag,h):
                            contact,mn9 = outcome(pose,goals,vector,row.sugar,False)
                    elif subsets:
                        contact,mn9 = outcome(pose,goals,vector,row.sugar,False,part=(h//2)%2)
                    elif pair_cut:
                        from importlib import import_module
                        with import_module("49zzbu_pair").disconnect(self.brain):
                            contact,mn9 = outcome(pose,goals,vector,row.sugar,False)
                    else:
                        contact,mn9 = outcome(pose,goals,vector,row.sugar,row.episode==5)
                    assert contact==row.contact
                    if not bilateral:
                        assert mn9==row.mn9
                    feeding.append(mn9)
                    times = np.rint((np.asarray(self.brain.mon.t[start:]/ms)-end_ms)*10).astype(int)
                    cells = np.asarray(self.brain.mon.i[start:])
                    early.append(np.bincount(cells[times<1000],minlength=len(self.brain.index)))
                    whole.append(np.bincount(cells[times>=1000],minlength=len(self.brain.index)))
                    n = 9000 if self.relays else 900
                    np.testing.assert_allclose(self.monitor.t[-n:]/ms,end_ms+100+np.arange(n)*(900/n),rtol=0,atol=1e-6)
                    value = np.array(self.monitor.v[:,-n:]/mV)
                    if self.relays:
                        ready = np.asarray(self.monitor.not_refractory[:,-n:],dtype=bool)
                        crossings = ((value>self.threshold)&ready).sum(1)
                        np.testing.assert_array_equal(crossings,whole[-1][self.ids])
                    if baseline:
                        assert self.relays
                        np.testing.assert_allclose(self.monitor.t[-12000:]/ms,end_ms-200+np.arange(12000)*.1,rtol=0,atol=1e-6)
                        value = np.array(self.monitor.v[:,-12000:]/mV)
                    if self.relay_voltage:
                        np.testing.assert_allclose(self.monitor.t[-10000:]/ms,end_ms+np.arange(10000)*.1,rtol=0,atol=1e-6)
                        value = np.array(self.monitor.v[:,-10000:]/mV)
                    signals.append(value)
                    print(h,row.arm,mn9,"verified",flush=True)
            if self.relays:
                with np.load(f"results/exp{original_tag}_{h}.npz") as original:
                    np.testing.assert_array_equal(early,original["early"])
                    np.testing.assert_array_equal(whole,original["whole"])
            if baseline:
                np.testing.assert_array_equal(signals[0][:,:2000],signals[1][:,:2000])
                with np.load(f"results/exp49zzas_{h}.npz") as prior:
                    np.testing.assert_array_equal(np.array(signals)[:,:,3000:],prior["v"])
            if self.boundary is not None:
                if self.gain:
                    self.boundary.feeding = feeding[-1]
                self.boundary.save(self.brain,baseline_tag,h,dest,end_ms,times,cells)
                continue
            if self.terminal_cut:
                assert len(rows)==1 and times.min()>=0 and times.max()<10000
                tmp = dest.with_suffix(".partial.npz")
                np.savez_compressed(tmp,times=times,cells=cells,roots=self.roots,indices=self.ids)
                tmp.replace(dest)
                continue
            if self.odour_drive:
                ticks = np.rint((np.asarray(self.brain.mon.t[:start]/ms)-end_ms)*10).astype(int)
                keep = ticks>=-5000
                with np.load(f"results/exp49zzdn_{original_tag}_{h}.npz") as r:
                    np.testing.assert_array_equal(ticks[keep],r["times"])
                    np.testing.assert_array_equal(np.asarray(self.brain.mon.i[:start])[keep],r["cells"])
                assert len(rows)==1 and times.min()>=0 and times.max()<10000
                tmp = dest.with_suffix(".partial.npz")
                extra = {}
                if self.withdrawal is not None:
                    with np.load(f"results/exp49zzdq_off_{original_tag}_{h}.npz") as r:
                        np.testing.assert_array_equal(pose,r["pose"])
                        np.testing.assert_array_equal(contact,r["contact"])
                    extra["settings"] = self.settings
                    if self.odour_drive in ("cold","interrupt","corrected"):
                        from brian2 import Hz
                        if self.odour_drive in ("interrupt","corrected"):
                            from importlib import import_module
                            extra["links"] = import_module("49zzdv_interrupt").interrupt(
                                self.brain,original_tag,h,times,cells,corrected=self.odour_drive=="corrected")
                        else:
                            self.brain.net.run(2000*ms)
                        for group in self.withdrawal.groups:
                            np.testing.assert_allclose(group.rates[:]/Hz,0)
                        np.testing.assert_allclose(self.brain.neurons.rfc[:]/ms,2.2)
                        times = np.rint((np.asarray(self.brain.mon.t[start:]/ms)-end_ms)*10).astype(int)
                        cells = np.asarray(self.brain.mon.i[start:])
                        assert times.min()>=0 and times.max()<30000
                        extra["cold_count"] = cold_count
                np.savez_compressed(tmp,times=times,cells=cells,pose=pose,contact=contact,rates=self.rates,**extra)
                tmp.replace(dest)
                continue
            if self.contact_noise:
                assert len(rows)==1 and times.min()>=0 and times.max()<10000
                tmp = dest.with_suffix(".partial.npz")
                np.savez_compressed(tmp,times=times,cells=cells,roots=self.roots,indices=self.ids,
                                    before=before,seed=contact_seed,contact=contact,pose=pose)
                tmp.replace(dest)
                continue
            if self.pam_events:
                with np.load(f"results/exp{original_tag}_{h}.npz") as original:
                    for key,data in [("early",early),("whole",whole),("mn9",feeding),("v",signals),
                                     ("roots",self.roots),("indices",self.ids)]:
                        np.testing.assert_array_equal(original[key],data)
                assert len(rows)==1 and times.min()>=0 and times.max()<10000
                tmp = dest.with_suffix(".partial.npz")
                if self.before_events:
                    with np.load(f"results/exp49zzdh_{original_tag}_{h}.npz") as prior:
                        np.testing.assert_array_equal(times,prior["times"])
                        np.testing.assert_array_equal(cells,prior["cells"])
                    ticks = np.rint((np.asarray(self.brain.mon.t[:start]/ms)-end_ms)*10).astype(int)
                    keep = ticks>=-5000
                    assert end_ms>=500 and ticks.max()<0
                    np.savez_compressed(tmp,times=ticks[keep],cells=np.asarray(self.brain.mon.i[:start])[keep],
                                        walk_ms=len(path)*50)
                else:
                    np.savez_compressed(tmp,times=times,cells=cells,roots=self.roots,indices=self.ids)
                tmp.replace(dest)
                continue
            if self.timing:
                np.savez_compressed(dest,**self.timing.record(original_tag,h,end_ms))
                continue
            np.savez_compressed(dest,mn9=feeding,v=signals,early=early,whole=whole,indices=self.ids,
                                roots=self.roots,side=self.side,types=self.types,threshold=self.threshold)


def summarize(df):
    rows = []
    for side in ["all","left","right"]:
        sub = df if side=="all" else df[df.side==side]
        agg = sub.groupby(["history","initial","sugar"]).agg(
            spikes=("spikes","sum"),early=("early","sum"),active=("active","mean"),
            voltage=("mean_mv","mean"),gap=("gap_mv","min")).unstack("sugar")
        assert len(agg)==8
        delta = agg.xs(1,axis=1,level=1)-agg.xs(0,axis=1,level=1)
        for key in ["spikes","early","active","voltage","gap"]:
            wins = (delta[key]>0).groupby("initial").sum()
            rows.append([side,key,agg[key][0].mean(),agg[key][1].mean(),delta[key].mean(),*wins.tolist()])
        def reliable(x):
            return (x>0).sum()>=7 and (x>0).groupby("initial").sum().min()>=3
        print(side,"spike pass",reliable(delta.spikes) and (agg.active[1]>=.1).sum()>=6 and
              delta.active.mean()>=.05,"voltage pass",reliable(delta.voltage) and delta.voltage.mean()>=.1,
              "min gap",sub.gap_mv.min(),"n",sub.root.nunique())
    return pd.DataFrame(rows,columns="side metric empty sugar difference wins_dm1_initial wins_dm4_initial".split())


def report():
    df = pd.read_csv("docs/49zzw-results.csv")
    samples = []
    for h in range(8):
        rows = df[(df.history==h)&(df.offset==0)]
        with np.load(f"results/exp49zzah_{h}.npz") as r:
            for i,row in enumerate(rows.itertuples()):
                v = r["v"][i]
                ids = r["indices"]
                spikes = r["whole"][i,ids]
                samples.append(pd.DataFrame(dict(history=h,initial=row.initial,arm=row.arm,
                    sugar=int(row.delivered),mn9=row.mn9,root=r["roots"],side=r["side"],cell=r["types"],
                    early=r["early"][i,ids],spikes=spikes,active=spikes>0,mean_mv=v.mean(1),
                    gap_mv=float(r["threshold"])-v.max(1))))
    data = pd.concat(samples,ignore_index=True)
    summary = summarize(data)
    print(summary.to_string(index=False))
    data.to_csv("docs/49zzah-cells.csv",index=False)
    summary.to_csv("docs/49zzah-summary.csv",index=False)


if __name__=="__main__":
    report()
