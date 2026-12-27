"""49zzan. Replace only taste feedback in two selected branch continuations."""
from importlib import import_module
from pathlib import Path
import numpy as np
import pandas as pd

base = import_module("49zzp_report")


def cases():
    df = pd.read_csv("docs/49zzam-results.csv",float_precision="round_trip")
    errors = df[~df.taste_ok]
    assert list(zip(errors.history,errors.arm))==[(4,"stay"),(6,"move")]
    return [df[(df.history==r.history)&(df.arm==r.arm)&(df.offset>=1)] for r in errors.itertuples()]


def simulate(block,edges,trial,outcome):
    rows = cases()[block]
    h = int(rows.history.iloc[0])
    dest = Path(f"results/exp49zzan_{h}.npz")
    if dest.exists():
        return
    edges.log.clear()
    edges.whole.clear()
    records,paths,obs,traces,final = [],[],[],[],[]
    with np.load(f"results/exp49zzam_{h}.npz") as r:
        t = int(rows.trial.iloc[0])
        edges.trace = r["traces"][t].copy()
        for i,row in enumerate(rows.itertuples()):
            traces.append(edges.trace.copy())
            chosen,vector,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            contact,mn9,left,right = outcome(pose,goals,vector,row.sugar,False)
            if not i:
                np.testing.assert_array_equal(edges.whole,r["whole"][2*t:2*t+2])
                np.testing.assert_allclose(scores,[row.first_score,row.second_score],rtol=0,atol=1e-7)
                old = r["trajectories"]
                np.testing.assert_allclose(path,old[old[:,0]==t,2:],rtol=0,atol=1e-7)
                assert (chosen,contact,mn9)==(row.chosen,row.contact,row.mn9)
                np.testing.assert_array_equal(.6*edges.trace-vector,r["traces"][t+1])
            if contact>=0:
                edges.contact(vector,30*int(min(left,right)>0))
            final.append(edges.trace.copy())
            paths.extend([[i,row.episode,*step] for step in path])
            obs.append(x)
            records.append([row.episode,row.seed,row.layout,row.first,row.sugar,chosen,contact,mn9,
                            50*len(path),min(z[13] for z in path),*scores,left,right])
            print(h,i,contact,mn9,left,right,flush=True)
    np.savez_compressed(dest,records=records,paths=paths,obs=obs,diag=np.array(edges.log).reshape(3,2,31),
                        traces=traces,final=final)


def audit(df,paths,a):
    rows = pd.concat(cases())
    model = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = model.beta.where(model.side=="right",0).to_numpy()
    scores = a["diag"][:,:,1:] @ beta
    np.testing.assert_allclose(scores,df[["first_score","second_score"]],atol=1e-7,rtol=0)
    np.testing.assert_array_equal(df.chosen,df["first"] ^ scores.argmax(axis=1))
    original = pd.read_csv("docs/49zzam-results.csv")
    with np.load("docs/49zzam-replay.npz") as old:
        for i,ref in enumerate(rows.itertuples()):
            row = df.iloc[i]
            assert all(row[k]==getattr(ref,k) for k in ["history","trial","episode","seed","layout","first","sugar"])
            if ref.offset==1:
                w = old["traces"][ref.Index]
                np.testing.assert_array_equal(old["mbon"][ref.Index],a["diag"][i,:,1:])
                assert row.mn9==ref.mn9 and row.contact==ref.contact
            np.testing.assert_array_equal(w,a["traces"][i])
            base.audit_path(paths[paths.trial==i],next(df.iloc[[i]].itertuples()))
            if row.contact>=0:
                z = a["obs"][i]-old["center"][a["diag"][i,:,0].astype(int)]
                j = int(row["first"]) ^ int(row.chosen)
                v = z[j]-z[1-j]
                w = .6*w+(1 if min(row.left,row.right)>0 else -1)*(v/max(1.,np.linalg.norm(v)))
            np.testing.assert_array_equal(w,a["final"][i])
            if ref.offset>=2:
                original.loc[ref.Index,"correct"] = row.contact==row.sugar
    late = original[original.offset>=2].groupby(["initial","history","offset"]).correct.all()
    counts = late.groupby(level=0).sum()
    print("conditional late pairs",counts.tolist())
    positive = (df.left>0)&(df.right>0)
    return (positive.eq(df.contact==df.sugar).all() and df.contact.eq(df.chosen).all()
            and df.up.min()>=.8 and df.contact.eq(df.sugar).all() and counts.min()>=6)


def report():
    bank = {k:[] for k in ["records","paths","obs","diag","traces","final"]}
    for i,h in enumerate([4,6]):
        with np.load(f"results/exp49zzan_{h}.npz") as r:
            for k in bank:
                bank[k].append(r[k])
            bank["paths"][-1][:,0] += 3*i
    a = {k:np.concatenate(v) for k,v in bank.items()}
    df = pd.DataFrame(a.pop("records"),columns=base.RECORD+["left","right"])
    for k in base.RECORD[:9]+["left","right"]:
        df[k] = df[k].astype(int)
    for k in ["history","trial","arm","offset"]:
        df[k] = pd.concat(cases())[k].to_numpy()
    paths = pd.DataFrame(a.pop("paths"),columns=base.PATH)
    print("passed",audit(df,paths,a))
    print(df.to_string(index=False))
    df.to_csv("docs/49zzan-results.csv",index=False)
    paths.to_csv("docs/49zzan-paths.csv",index=False)
    np.savez_compressed("docs/49zzan-replay.npz",**a)


if __name__=="__main__":
    report()
