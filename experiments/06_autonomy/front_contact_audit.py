"""Descriptive A111 timing audit. Do not change the registered scoring window."""
import numpy as np
import pandas as pd
from front_placement_report import load, PATTERNS, BASE, SEEDS, schedule


def audit(data):
    rows = []
    for h in "NH":
        for seed in SEEDS:
            f = data[h,seed]
            for j,(i,z,*_) in enumerate(schedule(seed)[1:-2],1):
                c = f[f"{i}_sham_control"]
                active = np.flatnonzero(c[:,3])
                if len(active)<2:
                    continue
                start = active[0]+1
                walk = np.repeat(c[start:,3].astype(bool),50)
                ticks = np.flatnonzero(walk)
                for k,plan in enumerate(f[f"{i}_plans"]):
                    leg = int(plan[0])
                    assert leg in (0,3)
                    assert int(round(c[active[k+1]-1,0]/.05))%2==int(leg==0)
                    assert set(plan[1:8].astype(int))==set(range(7*leg,7*leg+7))
                    offset = k*50
                    for arm in PATTERNS:
                        x = f[f"{i}_{arm}_trace"][:,leg]
                        walking = x[ticks[offset+40:offset+110]]
                        hit = np.flatnonzero(walking>0)
                        first = 40+hit[0] if hit.size else np.nan
                        elapsed = x[ticks[offset+40]:ticks[offset+110] if len(ticks)>offset+110 else len(x)]
                        contact = np.flatnonzero(elapsed>0)
                        wall = 40+contact[0] if contact.size else np.nan
                        rows.append([seed,j,h,arm,"LF" if leg==0 else "RF",len(walking)==70,
                                     first,wall,first<=70,70<first<110,first<70,wall<=70])
    d = pd.DataFrame(rows,columns="seed epoch history arm leg complete first_walk first_wall registered late before_end wall_by70".split())
    stats = []
    for (arm,leg,h),g in d.groupby(["arm","leg","history"]):
        full = g[g.complete]
        stats.append([arm,leg,h,len(g),g.registered.sum(),g.wall_by70.sum(),len(full),
                      full.late.sum(),full.first_walk.isna().sum(),full.first_walk.median() if full.first_walk.notna().any() else np.nan,
                      g.before_end.sum()])
    return dict(audit=d,timing=pd.DataFrame(stats,columns="arm leg history n by70 wall_by70 complete late missing median_walk before_end".split()))


if __name__=="__main__":
    frames = audit(load(True))
    for k,d in frames.items():
        d.to_csv(BASE+k+".csv",index=False)
    print(frames["timing"].to_string(index=False))
