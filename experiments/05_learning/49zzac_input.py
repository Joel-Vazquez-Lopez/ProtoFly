"""49zzac. Signed input accounting at distinct weak relays and LHCENT3."""
from importlib import import_module

import numpy as np
import pandas as pd

paired = import_module("49zzx_paths").paired


def consistent(change, side):
    return bool(change.mean()>0 and (change>0).sum()>=12 and
                all((change[side==i]>0).sum()>=5 for i in [0,1]))


def main():
    df = pd.read_csv("docs/49zzx-decisions.csv")
    routes = pd.read_csv("docs/49zzx-routes.csv")
    paths = routes[routes.family=="motor"].copy()
    stages = pd.read_csv("docs/49zzx-stages.csv")
    weak = stages[(stages.odor==0)&stages.first_failure&stages.route.str.startswith("motor-")].root
    selected = paths[paths.root.isin(weak) | (paths.type=="LHCENT3")].drop_duplicates("root")
    # Keep integer indices exact and deduplicate edges shared by several paths.
    pred = {k:set() for k in selected["index"]}
    for _,g in paths.groupby("route"):
        indices = g["index"].tolist()
        for a,b in zip(indices,indices[1:]):
            if b in pred:
                pred[b].add(a)
    with np.load("results/exp49j.npz") as graph:
        pre,post,signed,roots = [graph[k] for k in ("pre","post","signed","roots")]
        assert not np.isin(selected["index"],np.r_[graph["sources"],graph["walking"]]).any()
        keep = np.isin(post,selected["index"]) & (signed!=0)
        u,v,w = pre[keep],post[keep],signed[keep].astype(np.int64)
        np.testing.assert_array_equal(w,signed[keep])
    del pre,post,signed
    ids = np.unique(np.r_[u,selected["index"]])
    pieces = []
    for h in range(8):
        with np.load(f"results/exp49zzw_{h}.npz") as r:
            np.testing.assert_array_equal(roots,r["roots"])
            pieces.append(r["whole"][:,ids].reshape(-1,2,len(ids)))
    x = np.concatenate(pieces).astype(np.int64)
    rows,summary = [],[]
    for node in selected.itertuples():
        k = node.index
        assert paths[paths["index"]==k].expected.nunique()==1
        mask = v==k
        on_path = np.isin(u[mask],list(pred[k]))
        assert on_path.sum()==len(pred[k])
        inputs = x[:,:,np.searchsorted(ids,u[mask])]*w[mask]
        output = x[:,:,np.searchsorted(ids,k)]
        series = np.stack([inputs[:,:,on_path].sum(2),inputs[:,:,~on_path].sum(2),
                           inputs.clip(min=0).sum(2),inputs.clip(max=0).sum(2),inputs.sum(2),output],axis=-1)
        np.testing.assert_array_equal(series[:,:,0]+series[:,:,1],series[:,:,4])
        np.testing.assert_array_equal(series[:,:,2]+series[:,:,3],series[:,:,4])
        for o in (0,1):
            pairs,delta = paired(df,series,o)
            stable = pairs.offset>=2
            g = pairs[stable]
            side = g.side.to_numpy()
            signed_delta = delta[stable]*node.expected
            a,b,e,i,net,out = signed_delta.T
            np.testing.assert_array_equal(a+b,net)
            np.testing.assert_array_equal(e+i,net)
            ix = np.r_[g.move,g.stay]
            slot = df.loc[ix,"first"].to_numpy() ^ o
            raw = series[ix,slot]
            gross = (raw[:,2]-raw[:,3]).sum()
            share = abs(inputs[ix,slot][:,on_path]).sum()/gross if gross else np.nan
            for j,r in enumerate(g.itertuples()):
                rows.append([node.root,node.type,o,r.history,r.offset,r.side,node.expected,*signed_delta[j],
                             raw[j,5],raw[j+len(g),5]])
            route_ok = consistent(a,side)
            summary.append([node.root,node.type,o,len(pred[k]),mask.sum(),node.expected,share,a.mean(),b.mean(),
                            e.mean(),i.mean(),net.mean(),(a>0).sum(),(net>0).sum(),route_ok,consistent(net,side),
                            route_ok and b.mean() <= -.5*a.mean(),raw[:,5].sum(),(out==0).sum()])
    info = pd.DataFrame(summary,columns=("root cell odor route_sources sources sign share route other excitatory "
                          "inhibitory net route_wins net_wins route_ok net_ok cancellation spikes invariant").split())
    info.to_csv("docs/49zzac-input.csv",index=False)
    print(info.drop(columns="root").round(4).to_string(index=False))
    pd.DataFrame(rows,columns=("root cell odor history offset side sign route other excitatory inhibitory net "
                                "output move_spikes stay_spikes").split()).to_csv("docs/49zzac-pairs.csv",index=False)


if __name__ == "__main__":
    main()
