"""49zzax. Contact-only negative-input removal at left CB0114."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = 720575940621651327


def endpoints():
    paths = pd.read_csv("docs/49zzai-paths.csv")
    return sorted({int(p.split("/")[-1]) for p in paths.roots if int(p.split("/")[-2])==ROOT})


def simulate(histories,edges,trial,outcome,brain,roots,mn9):
    from brian2 import ms
    df = pd.read_csv("docs/49zzw-results.csv",float_precision="round_trip")
    target = brain.index[ROOT]
    syn = brain.synapses
    incoming = np.flatnonzero(syn.j[:]==target)
    cut = incoming[syn.w_[incoming]<0]
    assert len(cut)>0
    original = np.array(syn.w_[cut]).copy()
    print("negative inputs",len(cut),flush=True)
    for h in histories:
        dest = Path(f"results/exp49zzax_{h}.npz")
        if dest.exists():
            continue
        rows = df[(df.history==h)&(df.offset==0)]
        assert rows.arm.tolist()==["move","stay"]
        early,late,first = [],[],[]
        with np.load(f"results/exp49zzw_{h}.npz") as r, np.load(f"results/exp49zzah_{h}.npz") as prior:
            for i,row in enumerate(rows.itertuples()):
                t = row.trial
                edges.trace = r["traces"][t].copy()
                edges.log.clear()
                edges.whole.clear()
                chosen,vector,scores,_,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
                np.testing.assert_array_equal(edges.whole,r["whole"][2*t:2*t+2])
                np.testing.assert_allclose(scores,[row.first_score,row.second_score],rtol=0,atol=1e-7)
                old = r["trajectories"]
                np.testing.assert_allclose(path,old[old[:,0]==t,2:],rtol=0,atol=1e-7)
                assert chosen==row.chosen and row.contact>=0
                start = len(brain.mon.i)
                end_ms = float(brain.net.t/ms)
                np.testing.assert_array_equal(syn.w_[cut],original)
                try:
                    syn.w_[cut] = 0.
                    assert not syn.w_[cut].any()
                    contact,count = outcome(pose,goals,vector,row.sugar,False)
                finally:
                    syn.w_[cut] = original
                np.testing.assert_array_equal(syn.w_[cut],original)
                assert contact==row.contact
                times = np.rint((brain.mon.t[start:]/ms-end_ms)*10).astype(int)
                cells = np.asarray(brain.mon.i[start:])
                early.append(np.bincount(cells[times<1000],minlength=len(roots)))
                late.append(np.bincount(cells[times>=1000],minlength=len(roots)))
                assert late[-1][mn9].sum()==count
                assert prior["early"][i,target]+prior["whole"][i,target]==0
                spikes = times[cells==target]
                first.append(spikes[0]/10 if len(spikes) else np.nan)
                if not row.delivered and not len(spikes):
                    np.testing.assert_array_equal(early[-1],prior["early"][i])
                    np.testing.assert_array_equal(late[-1],prior["whole"][i])
                print(h,row.arm,len(spikes),count,flush=True)
        np.savez_compressed(dest,early=early,late=late,first=first,roots=roots,mn9=mn9,
                            sources=roots[syn.i[cut]],weights=original*1000)


def score(df):
    assert len(df)==16 and df.groupby("history").sugar.sum().eq(1).all()
    def diff(col):
        x = df.pivot(index=["history","initial"],columns="sugar",values=col)
        return x[1]-x[0]
    relay = df.pivot(index=["history","initial"],columns="sugar",values="relay")
    hit = (relay[1]>0)&(relay[0]==0)
    def reliable(wins):
        return wins.sum()>=7 and wins.groupby("initial").sum().min()>=3
    rows = []
    for k in endpoints():
        effect = diff(str(k))
        change = effect-diff("old_"+str(k))
        ok = all(x.mean()>=1 and reliable(x>0) for x in [effect,change])
        rows.append([k,effect.mean(),(effect>0).sum(),change.mean(),(change>0).sum(),ok])
    summary = pd.DataFrame(rows,columns="root effect wins change improved passed".split())
    print("relay",hit.sum(),hit.groupby("initial").sum().tolist(),reliable(hit))
    print(summary.to_string(index=False))
    print(df.groupby("sugar")[["relay","first_ms","old_pam","pam","old_mn9","mn9"]].mean())
    return summary


def report():
    df = pd.read_csv("docs/49zzw-results.csv")
    samples = []
    for h in range(8):
        rows = df[(df.history==h)&(df.offset==0)]
        with np.load(f"results/exp49zzax_{h}.npz") as r,np.load(f"results/exp49zzah_{h}.npz") as prior:
            pam = prior["indices"]
            roots = r["roots"]
            np.testing.assert_array_equal(roots[pam],prior["roots"])
            ids = np.searchsorted(roots,[ROOT,*endpoints()])
            np.testing.assert_array_equal(roots[ids],[ROOT,*endpoints()])
            assert np.isin(ids[1:],pam).all()
            cuts = pd.DataFrame(dict(source=r["sources"],weight_mv=r["weights"]))
            if h:
                pd.testing.assert_frame_equal(cuts,reference)
            else:
                reference = cuts
            for i,row in enumerate(rows.itertuples()):
                old,new = prior["whole"][i],r["late"][i]
                sample = dict(history=h,initial=row.initial,arm=row.arm,sugar=int(row.delivered),
                    relay=r["early"][i,ids[0]]+new[ids[0]],first_ms=r["first"][i],
                    old_pam=old[pam].sum(),pam=new[pam].sum(),old_mn9=row.mn9,mn9=new[r["mn9"]].sum())
                for j in ids[1:]:
                    sample["old_"+str(roots[j])] = old[j]
                    sample[str(roots[j])] = new[j]
                samples.append(sample)
    data = pd.DataFrame(samples)
    print(data.to_string(index=False))
    score(data).to_csv("docs/49zzax-summary.csv",index=False)
    data.to_csv("docs/49zzax-results.csv",index=False)
    reference.to_csv("docs/49zzax-inputs.csv",index=False)


if __name__=="__main__":
    report()
