"""49zzbr. Early PAM counts across panels on the same histories."""
import numpy as np
import pandas as pd


def gate(x):
    return ((x.mean(axis=0)>=1)&((x>0).sum(axis=0)>=7)&
            ((x[::2]>0).sum(axis=0)>=3)&((x[1::2]>0).sum(axis=0)>=3))


def main():
    trials = pd.read_csv("docs/49zzw-results.csv").query("offset==0")
    panels = {}
    roots = None
    for name,tag in [("empty","ah"),("reference","ah"),("balanced","bn"),("LB3c","bp_LB3c"),("LB3d","bp_LB3d")]:
        values = []
        for h in range(8):
            rows = trials[trials.history==h]
            assert rows.initial.eq(h%2).all() and rows.arm.tolist()==["move","stay"]
            idx, = np.flatnonzero(rows.delivered.to_numpy()==(name!="empty"))
            with np.load(f"results/exp49zz{tag}_{h}.npz") as r:
                if roots is None:
                    roots,side,cell = r["roots"],r["side"],r["types"]
                np.testing.assert_array_equal(roots,r["roots"])
                values.append(r["early"][0 if tag.startswith("bp") else idx,r["indices"]])
        panels[name] = np.stack(values).astype(int)
    obs,results = [],[]
    for name,x in panels.items():
        obs.append(pd.DataFrame(dict(panel=name,root=roots,side=side,cell=cell,
                                     **{f"h{i}":x[i] for i in range(8)})))
    for label,idx in [("all",np.ones(len(side),bool)),("left",side=="left"),("right",side=="right")]:
        for test,base in [(k,"empty") for k in panels if k!="empty"]+[("LB3c","LB3d"),("LB3d","LB3c")]:
            x,y = panels[test][:,idx],panels[base][:,idx]
            delta = x.sum(1)-y.sum(1)
            results.append([label,test,base,y.sum(1).mean(),x.sum(1).mean(),(y>0).sum(1).mean(),
                            (x>0).sum(1).mean(),delta.mean(),(delta>0).sum(),gate(delta),gate(x-y).sum()])
    out = pd.DataFrame(results,columns=("side test base baseline spikes active_base active_test "
                                       "gain wins passed individual").split())
    print(out.to_string(index=False))
    print("common",roots[gate(panels["balanced"]-panels["empty"])&gate(panels["LB3c"]-panels["empty"])&
                         gate(panels["LB3c"]-panels["LB3d"])])
    pd.concat(obs).to_csv("docs/49zzbr-cells.csv",index=False)
    out.to_csv("docs/49zzbr-summary.csv",index=False)


if __name__=="__main__":
    main()
