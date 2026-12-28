"""Fresh physical comparison of MN9 and CB0573 with matched seeds."""
from importlib import import_module
from pathlib import Path
import numpy as np
import pandas as pd

PATH = "docs/49zzak-schedule.csv"


def schedule():
    timing = np.random.default_rng(497000)
    sensory = np.random.default_rng(497001)
    switches = np.stack([timing.permutation([7,8]) for _ in range(2)])
    rows = []
    for h in range(4):
        switch = switches[h%2,h//2]
        for t,combo in enumerate(sensory.integers(4,size=switch+3)):
            rows.append([h,h%2,switch,t+1,497101+100*h+t,combo//2,combo%2])
    return pd.DataFrame(rows,columns="history initial switch episode seed layout first".split())


def simulate(block,edges,trial,outcome,paired=False,subtype_live=False,reference_control=False,proxy_control=False,repeat_proxy=False):
    compare_readers = reference_control or proxy_control
    if compare_readers:
        assert paired and subtype_live
        if repeat_proxy:
            assert proxy_control
            tag = "49zzci"
            manifest = import_module("49zzci_repeat").load()
        else:
            manifest = import_module("49zzch_live" if proxy_control else "49zzce_control").load()
            tag = "49zzch" if proxy_control else "49zzce"
    elif subtype_live:
        assert paired
        manifest = import_module("49zzbw_live").load()
        tag = "49zzbw"
    elif paired:
        manifest = import_module("49zzap_live").load()
        tag = "49zzap"
    else:
        manifest = pd.read_csv(PATH)
        pd.testing.assert_frame_equal(manifest,schedule())
        tag = "49zzak"
    rules = import_module("49zw_omissions")
    for h in (range(block,8,2) if paired else [block,3-block]):
        dest = Path(f"results/exp{tag}_{h}.npz")
        if dest.exists():
            continue
        memory = np.zeros((2,len(edges.trace)))
        records,paths,obs,diag,traces,final = [],[],[],[],[],[]
        rows = list(manifest[manifest.history==h].itertuples())
        if paired:
            rows.extend(rows[-4:])
        for t,row in enumerate(rows):
            stay = paired and t>=len(rows)-4
            if paired and t==len(rows)-8:
                fork = memory.copy()
                prior = {}
            if paired and t==len(rows)-4:
                memory = fork.copy()
            shared = np.array_equal(*memory)
            target = row.initial ^ int(row.episode>=row.switch and not stay)
            for j in (0,1):
                if compare_readers:
                    edges.use_reference = bool(j)
                if compare_readers or not j or not shared:
                    edges.trace = memory[j].copy()
                    edges.log.clear()
                    edges.whole.clear()
                    chosen,vector,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
                    if compare_readers and shared:
                        if not j:
                            first_counts = np.stack(edges.whole)
                        else:
                            np.testing.assert_array_equal(edges.whole,first_counts)
                    contact,mn9,cbl,cbr,*stim = outcome(pose,goals,vector,target,row.episode==5)
                    sample = np.array(edges.log)
                if paired and row.episode==row.switch:
                    if stay:
                        np.testing.assert_array_equal(edges.whole,prior[j])
                    else:
                        prior[j] = np.stack(edges.whole)
                feedback = mn9 if not j and not compare_readers else (-1 if contact<0 else 30*int(min(cbl,cbr)>0))
                traces.append(memory[j].copy())
                memory[j] = rules.update(memory[j],vector,feedback)
                final.append(memory[j].copy())
                paths.extend([[len(records),row.episode,*step] for step in path])
                obs.append(x)
                diag.append(sample)
                records.append([row.episode,row.seed,row.layout,row.first,target,chosen,contact,mn9,
                                50*len(path),min(z[13] for z in path),*scores,cbl,cbr,j,int(shared),*stim])
                print(h,row.episode,j,shared,contact,mn9,cbl,cbr,flush=True)
        tmp = dest.with_suffix(".partial.npz")
        np.savez_compressed(tmp,records=records,paths=paths,obs=obs,diag=diag,traces=traces,final=final)
        tmp.replace(dest)


def audit(df,paths,arrays):
    base = import_module("49zzp_report")
    cells = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = cells.beta.where(cells.side=="right",0).to_numpy()
    scores = arrays["diag"][:,:,1:] @ beta
    np.testing.assert_allclose(scores,df[["first_score","second_score"]],atol=1e-7,rtol=0)
    np.testing.assert_array_equal(df.chosen,df["first"] ^ scores.argmax(axis=1))
    manifest = schedule()
    for h in range(4):
        group = df[df.history==h]
        expected = manifest[manifest.history==h].reset_index(drop=True)
        for policy in [0,1]:
            g = group[group.policy==policy]
            pd.testing.assert_frame_equal(g[expected.columns].reset_index(drop=True),expected)
            w = np.zeros(5068)
            for row in g.itertuples():
                i = row.Index
                np.testing.assert_array_equal(arrays["traces"][i],w)
                assert row.sugar == row.initial ^ int(row.episode>=row.switch)
                base.audit_path(paths[paths.trial==i],row)
                assert (row.mn9<0)==(row.contact<0)
                if row.contact>=0:
                    z = arrays["obs"][i]-arrays["center"][arrays["diag"][i,:,0].astype(int)]
                    j = row.chosen ^ row.first
                    diff = z[j]-z[1-j]
                    positive = min(row.left,row.right)>0 if policy else row.mn9>=30
                    w = .6*w+(1 if positive else -1)*(diff/max(1.,np.linalg.norm(diff)))
                np.testing.assert_array_equal(w,arrays["final"][i])
        for _,pair in group.groupby("episode"):
            a,b = pair.index
            shared = np.array_equal(*arrays["traces"][[a,b]])
            assert pair.shared.eq(shared).all()
            if shared:
                for key in ["obs","diag"]:
                    np.testing.assert_array_equal(arrays[key][a],arrays[key][b])
                assert pair[base.RECORD+["left","right"]].nunique().eq(1).all()
                np.testing.assert_array_equal(*(paths.loc[paths.trial==i,base.PATH[1:]].to_numpy() for i in [a,b]))


def score(df):
    outcomes = []
    for policy,g in df.groupby("policy"):
        valid = g.contact>=0
        detected = g.mn9>=30 if policy==0 else (g.left>0)&(g.right>0)
        delivered = (g.contact==g.sugar)&(g.episode!=5)
        ok = valid & (delivered==detected)
        hit = g.contact==g.sugar
        late = g.episode>=g.switch+2
        outcomes.append(dict(policy=policy,upright=g.up.min(),reached=(g.contact==g.chosen).all(),
            errors=(~ok).sum(),false_positive=(detected&~delivered).sum(),
            sensitivity=detected[delivered].mean(),fork=ok[g.episode==g.switch].all(),
            acquisition=hit[g.episode.between(2,4)].sum(),omission=hit[g.episode==5].sum(),
            returns=hit[g.episode==6].sum(),late=hit[late].sum(),
            minimum=hit[late].groupby(g.history).sum().min(),direction=hit[late].groupby(g.initial).sum().min()))
    summary = pd.DataFrame(outcomes)
    a,b = summary.itertuples()
    passed = (b.upright>=.8 and b.reached and not b.false_positive and b.sensitivity>=.95 and b.fork
              and b.acquisition>=max(10,a.acquisition) and b.omission>=3 and b.returns>=max(3,a.returns)
              and b.late>=max(6,a.late) and b.minimum>=1 and b.direction>=3 and b.errors<a.errors
              and not df.shared.all())
    return summary,passed


def report():
    base = import_module("49zzp_report")
    dfs,trajectories = [],[]
    bank = {k:[] for k in ["traces","final","obs","diag"]}
    offset = 0
    for h in range(4):
        with np.load(f"results/exp49zzak_{h}.npz") as r:
            g = pd.DataFrame(r["records"],columns=base.RECORD+["left","right","policy","shared"])
            for col in base.RECORD[:9]+["left","right","policy","shared"]:
                g[col] = g[col].astype(int)
            g["history"],g["initial"] = h,h%2
            g["switch"] = int(schedule().query("history==@h").switch.iloc[0])
            p = pd.DataFrame(r["paths"],columns=base.PATH)
            p["trial"] = p.trial.astype(int)+offset
            offset += len(g)
            trajectories.append(p)
            dfs.append(g)
            for k in bank:
                bank[k].append(r[k])
    arrays = {k:np.concatenate(v) for k,v in bank.items()}
    with np.load("docs/49zzw-replay.npz") as a:
        arrays["center"] = a["center"]
    df = pd.concat(dfs,ignore_index=True)
    paths = pd.concat(trajectories,ignore_index=True)
    audit(df,paths,arrays)
    summary,passed = score(df)
    print(summary.to_string(index=False),"advance",passed,"physical episodes",len(df)-df.shared.sum()//2)
    print(df[(df.left.gt(0)&df.right.gt(0))!=df.mn9.ge(30)].to_string(index=False))
    df.to_csv("docs/49zzak-results.csv",index=False)
    paths.to_csv("docs/49zzak-paths.csv",index=False)
    summary.to_csv("docs/49zzak-summary.csv",index=False)
    np.savez_compressed("docs/49zzak-replay.npz",**arrays)


if __name__=="__main__":
    report()
