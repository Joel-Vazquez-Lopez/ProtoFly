"""A92. Compare body-frame onset motion across paired trajectories."""
import numpy as np
import pandas as pd
from carryover_report import BASE

OUT = "docs/phase2-a92-"


def analyze():
    d = pd.read_csv(BASE+"turns.csv").query('eligible and arm=="return"').reset_index(drop=True)
    values,excursions,contacts = [],[],[]
    with np.load(BASE+"forks.npz") as f:
        for r in d.itertuples():
            pair = []
            for name in ("native","return"):
                k = f"{r.seed}_{r.request}_{name}_"
                i = r.start-r.request
                theta = f[k+"poses"][i,5]
                vx,vy = f[k+"velocity"][i,3:5]
                v = complex(vx,vy)*np.exp(-1j*theta)
                pair.append(v)
            diff = pair[1]-pair[0]
            values.append([diff.real,diff.imag,abs(diff)])
        for name in ("native","keep","return"):
            k = f"657003_90_{name}_"
            up = f[k+"up"]
            low = np.flatnonzero(up<.8)
            excursions.append([name,len(up)-1,low[0] if low.size else -1,up.argmin(),up.min(),len(low),
                              low[-1] if low.size else -1,up[-100:].min(),up[-1]])
            for i,feet in enumerate(f[k+"feet"]):
                contacts.append([name,i*50,up[i*50],*feet])
    d[["forward","lateral","relative"]] = values
    d["angular"] = d.omega.abs()
    d["contact"] = (d.contacts>0).astype(float)
    rows,gaps = [],[]
    first = d.sort_values("request").drop_duplicates(["seed","epoch","lag"])
    for sample,p in [("all",d),("earliest",first)]:
        for lag,h in p.groupby("lag"):
            for key in ["relative","angular","contact"]:
                def average(x):
                    return x.mean() if key=="contact" else x.median()
                diff = []
                for seed,g in h.groupby("seed"):
                    if g.large.nunique()!=2:
                        continue
                    v = average(g.loc[g.large,key])-average(g.loc[~g.large,key])
                    gaps.append([sample,lag,key,seed,v])
                    diff.append(v)
                a,b = (average(h.loc[h.large==flag,key]) for flag in (False,True))
                n = sum(x>0 for x in diff)
                rows.append([sample,lag,key,len(h),a,b,n,len(diff),len(diff)>=8 and n>=.75*len(diff) and b>a])
    return dict(motion=d,summary=pd.DataFrame(rows,columns="sample lag measure n small large positive informative passed".split()),
                gaps=pd.DataFrame(gaps,columns="sample lag measure seed gap".split()),
                excursion=pd.DataFrame(excursions,columns="arm duration first minimum_ms minimum below_ms last final100_min end_up".split()),
                contacts=pd.DataFrame(contacts,columns="arm ms up lf lm lh rf rm rh".split()))


if __name__=="__main__":
    f = analyze()
    for name,d in f.items():
        d.to_csv(OUT+name+".csv",index=False)
    print(f["summary"].to_string(index=False))
    print(f["excursion"].to_string(index=False))
    print(f["contacts"].query("ms<151").to_string(index=False))
