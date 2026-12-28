"""Replay the two delayed choices with a single sign intervention."""
from importlib import import_module
import numpy as np
import pandas as pd

cp = import_module("49zzcp_errors")
base = cp.co.base


def inputs():
    errors,summary = cp.evaluate()
    assert errors.history.tolist()==[5,7] and (errors.offset==1).all()
    assert summary[~summary.correct].history.tolist()==[5,7]
    d = pd.read_csv("docs/49zzco-results.csv",float_precision="round_trip")
    with np.load("docs/49zzco-replay.npz") as f:
        a = dict(f)
    with np.load("docs/49zzw-replay.npz") as f:
        center = f["center"]
    bank = []
    for row in errors.itertuples():
        i = row.Index
        w = a["traces"][i]
        x = a["obs"][i]-center[a["diag"][i,:,0].astype(int)]
        j = row.chosen^row.first
        v = x[j]-x[1-j]
        corrected = 1.2*w-a["final"][i]
        np.testing.assert_allclose(corrected,.6*w-v/max(1.,np.linalg.norm(v)),atol=1e-12,rtol=0)
        bank.extend([a["traces"][i+1],corrected])
    return d.loc[errors.index+1],a,np.stack(bank)


def simulate(edges,trial,outcome):
    d,_,bank = inputs()
    edges.use_reference = True
    paths,records,obs,diag = [],[],[],[]
    for k,w in enumerate(bank):
        row = d.iloc[k//2]
        edges.trace = w.copy()
        edges.log.clear()
        edges.whole.clear()
        chosen,vector,scores,x,path,pose,goals,_ = trial(int(row.seed),int(row.layout),int(row["first"]))
        contact,mn9,left,right,*stim = outcome(pose,goals,vector,int(row.sugar),False)
        paths.extend([[k,row.episode,*step] for step in path])
        obs.append(x)
        diag.append(np.array(edges.log))
        records.append([row.episode,row.seed,row.layout,row["first"],row.sugar,chosen,contact,mn9,
                        50*len(path),min(z[13] for z in path),*scores,left,right,*stim])
        print(k,flush=True)
    np.savez_compressed("results/exp49zzcq.npz",records=records,paths=paths,obs=obs,diag=diag,traces=bank)


def audit(r):
    d,a,bank = inputs()
    np.testing.assert_array_equal(r["traces"],bank)
    paths = pd.read_csv("docs/49zzco-paths.csv",float_precision="round_trip")
    p = pd.DataFrame(r["paths"],columns=base.PATH)
    g = pd.DataFrame(r["records"],columns=base.RECORD+["left","right","stimulus","drive","off_drive"])
    for c in base.RECORD[:9]+["left","right"]:
        g[c] = g[c].astype(int)
    scores = cp.co.cj.ci.ch.reconstruct(g.assign(policy=1),r,np.zeros((4,2)))
    np.testing.assert_allclose(scores,g[["first_score","second_score"]],atol=1e-7,rtol=0)
    np.testing.assert_array_equal(g.chosen,g["first"]^scores.argmax(1))
    for k,row in enumerate(g.itertuples()):
        j = d.index[k//2]
        path = p[p.trial==k]
        base.audit_path(path,row)
        assert len(path)*50==row.ms and path.up.min()==row.up
        cols = base.RECORD[:5]
        np.testing.assert_array_equal(g.loc[k,cols],d.loc[j,cols])
        if k%2==0:
            np.testing.assert_allclose(g.loc[k].to_numpy(float),d.loc[j,g.columns].to_numpy(float),atol=1e-7,rtol=0)
            for key in ["obs","diag"]:
                np.testing.assert_array_equal(r[key][k],a[key][j])
            np.testing.assert_array_equal(path[base.PATH[1:]],paths.loc[paths.trial==j,base.PATH[1:]])
    g["history"] = np.repeat(d.history.to_numpy(),2)
    g["corrected"] = g.index%2==1
    g["margin"] = (g.first_score-g.second_score)*(1-2*(g["first"]^g.sugar))
    c = g[g.corrected]
    passed = ((c.contact==0)&(c.margin>0)&(c.up>=.8)&(c.stimulus==1)&(c.drive==1200)&
              (c.off_drive==0)&(c.left>0)&(c.right>0)).all()
    return g,passed


if __name__=="__main__":
    with np.load("results/exp49zzcq.npz") as f:
        r = dict(f)
    g,passed = audit(r)
    print(g.to_string(index=False),passed)
    g.to_csv("docs/49zzcq-results.csv",index=False)
    np.savez_compressed("docs/49zzcq-replay.npz",**r)
