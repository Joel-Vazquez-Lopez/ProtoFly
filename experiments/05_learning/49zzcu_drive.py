"""Late signed input estimates for active PAM types."""
from importlib import import_module
import numpy as np
import pandas as pd


def collect():
    roots,u,v,w,_,_ = import_module("49zzbl_lb4b").graph()
    cb = import_module("49zzaj_taste_check").ROOTS
    ref = pd.read_csv("docs/49zzbp-pam.csv").query("cell in ['PAM05','PAM06','PAM08']")
    cells = ref.drop_duplicates("root").sort_values("root")
    ids = np.searchsorted(roots,cells.root)
    np.testing.assert_array_equal(roots[ids],cells.root)
    keep = np.isin(v,ids)
    with np.load("results/exp49j.npz") as f:
        keep &= ~np.isin(u,f["sources"])
    pre,post,weight = u[keep],np.searchsorted(ids,v[keep]),w[keep].astype(float)
    direct = np.isin(roots[pre],cb)
    rows = []
    for tag in ["bp","bs"]:
        for panel in ["LB3c","LB3d"]:
            for h in range(8):
                with np.load(f"results/exp49zz{tag}_{panel}_{h}.npz") as r:
                    np.testing.assert_array_equal(roots[r["indices"]],r["roots"])
                    x = r["whole"][0].astype(int)
                drive = x[pre]*weight
                g = cells[["root","cell","side"]].copy()
                g["tag"],g["panel"],g["history"],g["spikes"] = tag,panel,h,x[ids]
                for key,val in [("net",drive),("positive",drive.clip(min=0)),
                                ("negative",drive.clip(max=0)),("cb",drive*direct)]:
                    g[key] = np.bincount(post,weights=val,minlength=len(ids))
                rows.append(g)
    return pd.concat(rows,ignore_index=True)


def audit(d):
    np.testing.assert_allclose(d.net,d.positive+d.negative,atol=1e-8)
    rows = []
    for tag,g in d.groupby("tag"):
        ref = pd.read_csv(f"docs/49zz{tag}-pam.csv").query("cell in ['PAM05','PAM06','PAM08']")
        assert len(ref)==len(g)==len(g.merge(ref,validate="1:1"))
        for (cell,side),z in g.groupby(["cell","side"]):
            s = z.groupby(["panel","history"])[["net","positive","negative","cb"]].sum()
            delta = s.loc["LB3c"]-s.loc["LB3d"]
            ok = delta.net>0
            rows.append([tag,cell,side,*delta.mean(),ok.sum(),ok[::2].sum(),ok[1::2].sum(),
                         delta.net.mean()>0 and ok.sum()>=7 and min(ok[::2].sum(),ok[1::2].sum())>=3])
    return pd.DataFrame(rows,columns="tag cell side net positive negative cb n even odd passed".split())


if __name__=="__main__":
    d = collect()
    s = audit(d)
    print(s.to_string(index=False))
    print("nonzero CB",d.cb.ne(0).sum())
    d.to_csv("docs/49zzcu-inputs.csv",index=False)
    s.to_csv("docs/49zzcu-summary.csv",index=False)
