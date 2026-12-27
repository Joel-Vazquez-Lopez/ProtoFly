"""49zzbo. Paired route failures under two sensory input panels."""
from importlib import import_module

import numpy as np
import pandas as pd

ai = import_module("49zzai_taste")


def analyze(panel,series,starts):
    roots,ann,pam,routes,*_ = ai.graph(starts)
    trials = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    samples = []
    for h in range(8):
        rows = trials[trials.history==h]
        assert rows.initial.eq(h%2).all() and rows.arm.tolist()==["move","stay"] and rows.delivered.sum()==1
        with np.load(f"results/exp49zz{series}_{h}.npz") as r:
            samples.append(r["whole"][np.argsort(rows.delivered.to_numpy())])
    x = np.stack(samples).astype(np.int64)
    delta = x[:,1]-x[:,0]
    nodes = set(pam)|set(np.searchsorted(roots,starts))|set(np.searchsorted(roots,import_module("49zzaj_taste_check").ROOTS))
    nodes.update(k for path in routes for k in path)
    good = {k:ai.passes(delta[:,k],True) for k in nodes}
    silent = ~x.any(axis=(0,1))
    records = []
    for path in routes:
        failure = next((i for i,k in enumerate(path) if not good[k]),-1)
        records.append([len(path)-1,failure,roots[path[-1]],ann.side.iloc[path[-1]],
            "/".join(map(str,roots[path])),ann.side.iloc[path[0]],roots[path[0]],roots[path[1]],
            roots[path[-2]],roots[path[failure]] if failure>=0 else -1,
            "passed" if failure<0 else "silent" if silent[path[failure]] else "active"])
    paths = pd.DataFrame(records,columns=("edges first_failure pam side roots input_side source "
        "first_relay last_input failed_root status").split())
    if panel=="reference":
        prior = pd.read_csv("docs/49zzai-paths.csv")
        assert len(paths)==len(prior)==719
        pd.testing.assert_frame_equal(paths[prior.columns],prior)
    paths["panel"] = panel
    ids = sorted(nodes)
    cells = ann.iloc[ids][["cell_type","side"]].copy()
    cells["panel"] = panel
    cells["stimulated"] = cells.index.isin(starts)
    cells["empty"] = x[:,0,ids].mean(0)
    cells["sugar"] = x[:,1,ids].mean(0)
    cells["passes"] = [good[k] for k in ids]
    for h in range(8):
        cells[f"d{h}"] = delta[h,ids]
    print(panel,"stimulus passes",cells.loc[cells.stimulated,"passes"].sum(),
          "individual PAM",sum(good[k] for k in pam))
    print(paths.groupby(["input_side","side"]).pam.nunique())
    print(paths.groupby(["first_failure","status","side"]).size())
    print(paths.groupby(["first_failure","status"]).failed_root.nunique())
    for i in [0,1,2,3]:
        prefix = {path[i] for path in routes if len(path)>i and all(good[k] for k in path[:i+1])}
        print(i,len(prefix))
    print(cells[cells.cell_type=="CB0573"].to_string())
    return paths,cells.reset_index()


if __name__=="__main__":
    m = pd.read_csv("docs/49zzbn-panel.csv")
    a,b = [analyze(panel,series,m[panel].tolist()) for panel,series in
           [("reference","ah"),("balanced","bn")]]
    sets = [set(p.loc[(p.first_failure>1)|(p.first_failure==-1),"first_relay"]) for p,c in [a,b]]
    print("shared",a[1][a[1].root_id.isin(sets[0]&sets[1])].to_string(index=False))
    pd.concat([a[0],b[0]]).to_csv("docs/49zzbo-paths.csv",index=False)
    pd.concat([a[1],b[1]]).to_csv("docs/49zzbo-cells.csv",index=False)
