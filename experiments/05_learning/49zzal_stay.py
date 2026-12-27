"""49zzal. Matched no-switch extension to 49zzak."""
from importlib import import_module
from pathlib import Path
import numpy as np
import pandas as pd

live = import_module("49zzak_live")


def simulate(block,edges,trial,outcome):
    manifest = pd.read_csv(live.PATH)
    pd.testing.assert_frame_equal(manifest,live.schedule())
    for h in [block,3-block]:
        dest = Path(f"results/exp49zzal_{h}.npz")
        if dest.exists():
            continue
        rows = manifest[(manifest.history==h)&(manifest.episode>=manifest.switch)]
        with np.load(f"results/exp49zzak_{h}.npz") as r:
            edges.trace = r["traces"][-8].copy()
        edges.log.clear()
        edges.whole.clear()
        records,paths,obs,traces,final = [],[],[],[],[]
        for i,row in enumerate(rows.itertuples()):
            traces.append(edges.trace.copy())
            chosen,vector,scores,x,path,pose,goals,_ = trial(row.seed,row.layout,row.first)
            contact,mn9 = outcome(pose,goals,vector,row.initial,False)
            final.append(edges.trace.copy())
            paths.extend([[i,row.episode,*step] for step in path])
            obs.append(x)
            records.append([row.episode,row.seed,row.layout,row.first,row.initial,chosen,contact,mn9,
                            50*len(path),min(z[13] for z in path),*scores])
            print(h,i,contact,mn9,flush=True)
        np.savez_compressed(dest,records=records,paths=paths,obs=obs,diag=np.array(edges.log).reshape(4,2,31),
                            traces=traces,final=final)


def audit(df,paths,arrays):
    base = import_module("49zzp_report")
    schedule = live.schedule()
    expected = schedule[schedule.episode>=schedule.switch].reset_index(drop=True)
    pd.testing.assert_frame_equal(df[expected.columns],expected)
    assert df.initial.eq(df.sugar).all()
    move = pd.read_csv("docs/49zzak-results.csv",float_precision="round_trip")
    move = move[(move.policy==0)&(move.episode>=move.switch)]
    pd.testing.assert_frame_equal(move[expected.columns].reset_index(drop=True),expected)
    origin = pd.read_csv("docs/49zzak-paths.csv",float_precision="round_trip")
    cells = pd.read_csv("docs/49zzg-cells.csv",float_precision="round_trip")
    beta = cells.beta.where(cells.side=="right",0).to_numpy()
    scores = arrays["diag"][:,:,1:] @ beta
    np.testing.assert_allclose(scores,df[["first_score","second_score"]],atol=1e-7,rtol=0)
    np.testing.assert_array_equal(df.chosen,df["first"] ^ scores.argmax(axis=1))
    with np.load("docs/49zzak-replay.npz") as a:
        center = a["center"]
        for row,ref in zip(df.itertuples(),move.itertuples()):
            i = row.Index
            p = paths[paths.trial==i]
            base.audit_path(p,row)
            if row.episode==row.switch:
                w = a["traces"][ref.Index]
                for k in ["obs","diag"]:
                    np.testing.assert_array_equal(arrays[k][i],a[k][ref.Index])
                assert row.chosen==ref.chosen and row.contact==ref.contact
                np.testing.assert_array_equal([row.first_score,row.second_score],[ref.first_score,ref.second_score])
                np.testing.assert_array_equal(p[base.PATH[1:]],origin.loc[origin.trial==ref.Index,base.PATH[1:]])
            np.testing.assert_array_equal(arrays["traces"][i],w)
            if row.contact>=0:
                x = arrays["obs"][i]-center[arrays["diag"][i,:,0].astype(int)]
                j = row.first ^ row.chosen
                v = x[j]-x[1-j]
                w = .6*w+(1 if row.mn9>=30 else -1)*(v/max(1.,np.linalg.norm(v)))
            np.testing.assert_array_equal(arrays["final"][i],w)
    return move


def score(df,move):
    pairs = df[["history","initial","episode"]].copy()
    pairs["offset"] = df.episode-df.switch
    pairs["stay"] = df.contact==df.sugar
    pairs["move"] = (move.contact==move.sugar).to_numpy()
    pairs["both"] = pairs.stay & pairs.move
    taste = (df.contact>=0)&((df.mn9>=30)==pairs.stay)
    late = pairs[pairs.offset>=2]
    passed = ((df.contact==df.chosen).all() and df.up.min()>=.8 and taste.sum()>=15 and
              taste[pairs.offset==0].all() and late.both.sum()>=6 and
              late.groupby("initial").both.sum().min()>=3 and late.groupby("history").both.sum().min()>=1)
    print(pairs.to_string(index=False), "min up",df.up.min(),"taste",taste.sum(),"pass",passed)
    return pairs


def report():
    base = import_module("49zzp_report")
    bank = {k:[] for k in ["records","paths","obs","diag","traces","final"]}
    for h in range(4):
        with np.load(f"results/exp49zzal_{h}.npz") as r:
            for k in bank:
                bank[k].append(r[k])
            bank["paths"][-1][:,0] += 4*h
    arrays = {k:np.concatenate(v) for k,v in bank.items()}
    df = pd.DataFrame(arrays.pop("records"),columns=base.RECORD)
    for k in base.RECORD[:9]:
        df[k] = df[k].astype(int)
    df["history"] = np.repeat(np.arange(4),4)
    df["initial"] = df.history%2
    df["switch"] = df.groupby("history").episode.transform("min")
    paths = pd.DataFrame(arrays.pop("paths"),columns=base.PATH)
    move = audit(df,paths,arrays)
    score(df,move).to_csv("docs/49zzal-pairs.csv",index=False)
    df.to_csv("docs/49zzal-results.csv",index=False)
    paths.to_csv("docs/49zzal-paths.csv",index=False)
    np.savez_compressed("docs/49zzal-replay.npz",**arrays)


if __name__=="__main__":
    report()
