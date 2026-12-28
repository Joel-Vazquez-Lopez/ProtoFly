"""Late input to the only positive two-edge CB0573 to PAM relay."""
from importlib import import_module
import numpy as np
import pandas as pd


def collect():
    roots,u,v,w,ann,_ = import_module("49zzbl_lb4b").graph()
    graph = pd.read_csv("docs/49zzcv-targets.csv")
    route = graph[graph.route].sort_values("origin")
    assert route.target.unique().tolist()==[720575940638663221]
    i = np.searchsorted(roots,route.target.iloc[0])
    pam = pd.read_csv("docs/49zzbp-pam.csv").root.unique()
    m = (u==i)&np.isin(roots[v],pam)&(w>0)
    assert m.sum()==1
    j = v[m][0]
    print(roots[j],ann.iloc[j].cell_type,ann.iloc[j].side,w[m][0])
    keep = v==i
    with np.load("results/exp49j.npz") as f:
        keep &= ~np.isin(u,f["sources"])
    pre,weight = u[keep],w[keep]
    cb = np.isin(roots[pre],route.source)
    np.testing.assert_array_equal(np.sort(weight[cb]),[5,7])
    rows = []
    for tag in ["bp","bs"]:
        for panel in ["LB3c","LB3d"]:
            for h in range(8):
                with np.load(f"results/exp49zz{tag}_{panel}_{h}.npz") as r:
                    x = r["whole"][0].astype(int)
                drive = x[pre]*weight
                rows.append([tag,panel,h,x[i],roots[j],x[j],drive.sum(),drive.clip(min=0).sum(),
                             drive.clip(max=0).sum(),drive[cb].sum()])
    return pd.DataFrame(rows,columns="tag panel history relay endpoint spikes net positive negative cb".split())


def audit(d):
    assert (d.relay==0).all() and (d.net==d.positive+d.negative).all()
    rows = []
    for tag,g in d.groupby("tag"):
        pam = pd.read_csv(f"docs/49zz{tag}-pam.csv")
        assert len(g.merge(pam.rename(columns={"root":"endpoint"}),validate="1:1"))==16
        c = pd.read_csv(f"docs/49zz{tag}-contacts.csv").set_index(["panel","history"])
        np.testing.assert_array_equal(g.set_index(["panel","history"]).cb,5*c.left+7*c.right)
        for key in ["cb","net"]:
            a,b = [g[g.panel==p].sort_values("history")[key].to_numpy() for p in ["LB3c","LB3d"]]
            delta = a-b
            ok = delta>0
            rows.append([tag,key,delta.mean(),ok.sum(),ok[::2].sum(),ok[1::2].sum(),
                         delta.mean()>0 and ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3])
    return pd.DataFrame(rows,columns="tag key mean n even odd passed".split())


if __name__=="__main__":
    d = collect()
    print(audit(d))
    g = d.groupby(["tag","panel"])[["net","positive","negative","cb","spikes"]].mean()
    print(g.assign(fraction=g.cb/g.positive))
    d.to_csv("docs/49zzcw-inputs.csv",index=False)
