"""A77. Match histories through the first use of the guard."""
import numpy as np
import pandas as pd
from support_report import confirmed
from transfer import residual, groups
from handover import SEEDS

BASE = "docs/phase2-a77-"


def analyze():
    rows, trace = [], []
    with np.load("docs/phase2-a72-guard.npz") as g, np.load("docs/phase2-a72-pause.npz") as p:
        for seed in SEEDS:
            a = f"{seed}_guard_"
            b = f"{seed}_pause_"
            r = g[a+"restarts"]
            use = np.flatnonzero(r[:,4]==500)
            if not len(use):
                continue
            j = use[0]
            t = int(r[j,0])
            assert t+100<=12000 and (len(use)==1 or r[use[1],0]>=t+100)
            err = []
            for key, count in [("up",t), ("sensor",t+1), ("lean",t+1), ("gains",t+1),
                               ("poses",t//50+1), ("control",t//50), ("ramps",j)]:
                x,y = g[a+key][:count],p[b+key][:count]
                np.testing.assert_allclose(x,y,atol=1e-7,rtol=0)
                err.append(abs(x-y).max(initial=0.))
            ga,pa = g[a+"up"][t:t+100],p[b+"up"][t:t+100]
            rows.append([seed,t,max(err),pa.min(),ga.min(),ga.min()-pa.min()])
            if seed==657014 and t==1550:
                out,stay = groups(int(r[j,1]))
                for f,k,label in [(g,a,"guard"),(p,b,"pause")]:
                    sensor,weight = f[k+"sensor"],f[k+"weight"]
                    ok = confirmed(sensor,weight)
                    ramps = f[k+"ramps"][j]
                    for dt in range(1,51):
                        net = residual(sensor[t+dt],weight)
                        trace.append([label,dt,ramps[dt*10-1,1],f[k+"up"][t+dt-1],*f[k+"lean"][t+dt],
                                      ok[t+dt,stay].sum(),ok[t+dt,out].sum(),net[stay].sum(),net[out].sum()])
    return dict(pairs=pd.DataFrame(rows,columns="seed start max_error pause guard gain".split()),
                trace=pd.DataFrame(trace,columns="mode dt applied up lean_x lean_y remaining outgoing remaining_force outgoing_force".split()))


if __name__=="__main__":
    f = analyze()
    for name,d in f.items():
        d.to_csv(BASE+name+".csv", index=False)
    print(f["pairs"].round(5).to_string(index=False))
    print(f["trace"].query("dt in [9,11,20,30,50]").round(3).to_string(index=False))
