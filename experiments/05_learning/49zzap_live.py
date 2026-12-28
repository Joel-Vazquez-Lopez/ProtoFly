"""49zzap. Matched policies with separate stay and move memories."""
from importlib import import_module
from pathlib import Path
import numpy as np
import pandas as pd

base = import_module("49zzp_report")
balanced = import_module("49zzw_report")
schedule = import_module("49zzw_schedule")
PATH = Path("docs/49zzap-schedule.csv")


def load():
    df = pd.read_csv(PATH)
    pd.testing.assert_frame_equal(df,schedule.schedule(499000))
    assert len(df)==df.seed.nunique()==84
    for p in Path("docs").glob("49*-*.csv"):
        if not p.name.startswith("49zzap-") and "seed" in pd.read_csv(p,nrows=0).columns:
            assert not df.seed.isin(pd.read_csv(p,usecols=["seed"]).seed).any(),p
    return df


def audit(df,paths,a,loader=load,reconstruct=None):
    manifest = loader()
    cells = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    scores = a["diag"][:,:,1:] @ cells.beta.where(cells.side=="right",0).to_numpy()
    if reconstruct:
        scores = reconstruct(df,a,scores)
    np.testing.assert_allclose(scores,df[["first_score","second_score"]],atol=1e-7,rtol=0)
    np.testing.assert_array_equal(df.chosen,df["first"] ^ scores.argmax(axis=1))
    def identical(i,j):
        for key in ["obs","diag","traces"]:
            np.testing.assert_array_equal(a[key][i],a[key][j])
        np.testing.assert_array_equal(*(paths.loc[paths.trial==k,base.PATH[1:]].to_numpy() for k in [i,j]))
        for col in ["seed","first","layout","chosen","contact","first_score","second_score"]:
            assert df.at[i,col]==df.at[j,col]
    for h in range(8):
        g = df[df.history==h]
        rows = manifest[manifest.history==h]
        expected = pd.concat([rows,rows.tail(4)],ignore_index=True)
        for policy in [0,1]:
            part = g[g.policy==policy]
            pd.testing.assert_frame_equal(part[expected.columns].reset_index(drop=True),expected)
            w = np.zeros(5068)
            for row in part.itertuples():
                i = row.Index
                if row.offset==0:
                    if row.arm=="move":
                        start = i
                        fork = w.copy()
                    else:
                        w = fork.copy()
                        identical(start,i)
                assert row.sugar==row.initial ^ int(row.arm=="move")
                np.testing.assert_array_equal(w,a["traces"][i])
                base.audit_path(paths[paths.trial==i],row)
                if row.contact>=0:
                    x = a["obs"][i]-a["center"][a["diag"][i,:,0].astype(int)]
                    j = row.chosen ^ row.first
                    v = x[j]-x[1-j]
                    detected = min(row.left,row.right)>0 if policy or reconstruct else row.mn9>=30
                    w = .6*w+(1 if detected else -1)*(v/max(1.,np.linalg.norm(v)))
                np.testing.assert_array_equal(w,a["final"][i])
        for _,pair in g.groupby(["episode","arm"]):
            i,j = pair.index
            shared = np.array_equal(a["traces"][i],a["traces"][j])
            assert pair.shared.eq(shared).all()
            if shared and reconstruct:
                for key in ["obs","diag","traces"]:
                    np.testing.assert_array_equal(a[key][i],a[key][j])
            elif shared:
                identical(i,j)
                assert pair[["mn9","left","right"]].nunique().eq(1).all()


def report(tag="49zzap",loader=load,contact_check=None,reconstruct=None):
    manifest = loader()
    frames,paths = [],[]
    bank = {k:[] for k in ["traces","final","obs","diag"]}
    offset = 0
    for h in range(8):
        with np.load(f"results/exp{tag}_{h}.npz") as r:
            g = pd.DataFrame(r["records"],columns=base.RECORD+["left","right","policy","shared"]+
                             (["stimulus","drive","off_drive"] if contact_check else []))
            for col in base.RECORD[:9]+["left","right","policy","shared"]:
                g[col] = g[col].astype(int)
            g["history"],g["initial"] = h,h%2
            g["switch"] = int(manifest[manifest.history==h].switch.iloc[0])
            g["offset"] = g.episode-g.switch
            g["arm"] = np.where(g.offset<0,"prefix","move")
            g.loc[g.index[-8:],"arm"] = "stay"
            p = pd.DataFrame(r["paths"],columns=base.PATH)
            p["trial"] = p.trial.astype(int)+offset
            offset += len(g)
            paths.append(p)
            frames.append(g)
            for k in bank:
                bank[k].append(r[k])
    a = {k:np.concatenate(v) for k,v in bank.items()}
    with np.load("docs/49zzw-replay.npz") as r:
        a["center"] = r["center"]
    df = pd.concat(frames,ignore_index=True)
    paths = pd.concat(paths,ignore_index=True)
    audit(df,paths,a,loader,reconstruct)
    if contact_check:
        contact_check(df)
    df["correct"] = df.contact==df.sugar
    df["delivered"] = df.correct & (df.episode!=5)
    df["detected"] = np.where(df.policy==0,df.mn9>=30,(df.left>0)&(df.right>0))
    if reconstruct:
        df["detected"] = (df.left>0)&(df.right>0)
    df["taste_ok"] = (df.contact>=0)&(df.delivered==df.detected)
    df["target_side"] = df.layout ^ df.sugar
    df["target_order"] = df["first"] ^ df.sugar
    summaries = []
    for policy,g in df.groupby("policy"):
        pairs,s,gates = balanced.metrics(g.reset_index(drop=True))
        pairs.to_csv(f"docs/{tag}-pairs-{policy}.csv",index=False)
        summaries.append(dict(policy=policy,passed=all(gates.values()),errors=(~g.taste_ok).sum(),
                              fp=(g.detected&~g.delivered).sum(),acq=s.acq.sum(),
                              returns=s["return"].sum(),late=s.late.sum()))
    summary = pd.DataFrame(summaries)
    x,y = summary.itertuples()
    advance = (y.passed and y.errors<x.errors and y.fp<=x.fp and y.acq>=x.acq and
               y.returns>=x.returns and y.late>=x.late and y.returns+y.late>x.returns+x.late)
    if reconstruct:
        advance = (y.passed and y.acq>=x.acq and y.returns>=x.returns and
                   y.errors<=x.errors and y.late>=x.late+2)
        print(summary.to_string(index=False),"positive control",advance,"physical",len(df))
        print("ties",df.first_score.eq(df.second_score).groupby(df.policy).sum())
        print("plus one",df[df.offset==1].groupby(["policy","history"]).correct.all().groupby(level=0).sum())
    else:
        print(summary.to_string(index=False),"replace",advance,"physical",len(df)-df.shared.sum()//2)
    summary.to_csv(f"docs/{tag}-summary.csv",index=False)
    df.to_csv(f"docs/{tag}-results.csv",index=False)
    paths.to_csv(f"docs/{tag}-paths.csv",index=False)
    np.savez_compressed(f"docs/{tag}-replay.npz",**a)


if __name__=="__main__":
    report()
