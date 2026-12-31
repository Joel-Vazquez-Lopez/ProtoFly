"""A67. Reconstruct the first support exchange at each restart."""
import numpy as np
import pandas as pd
from support_report import confirmed
from support import SEEDS, LEGS

BASE = "docs/phase2-a67-"


def groups(walking):
    return ([1, 3, 5], [0, 2, 4]) if walking%100==0 else ([0, 2, 4], [1, 3, 5])


def residual(row, weight):
    return np.where(row[:, 1]>0, (row[:, 2]-40*row[:, 3])/weight, 0.)


def deficient(count, force):
    return count<2 or force<.6


def analyze():
    rows, detail = [], []
    with np.load("docs/phase2-a66-original.npz") as f:
        for seed in SEEDS:
            k = f"{seed}_original_"
            c, sensor, weight = (f[k+key] for key in ("control", "sensor", "weight"))
            up = np.r_[f[k+"poses"][0, 6], f[k+"up"]]
            w = c[:, 3].astype(bool)
            ok = confirmed(sensor, weight)
            for i in np.flatnonzero(w & ~np.r_[False, w[:-1]])[1:]:
                start = i*50
                if up[:start+1].min()<.8:
                    break
                out, stay = groups(int(w[:i].sum())*50)
                label = "".join(LEGS[l] for l in out)
                end = min(start+101, len(up))
                release = np.flatnonzero((sensor[start:start+51, out, 3]==0).all(axis=1))
                for t in range(start-10, start+51):
                    r = sensor[t]
                    net = residual(r, weight)
                    rec = dict(seed=seed, start=start, outgoing=label, dt=t-start, up=up[t],
                               remaining=ok[t, stay].sum(), leaving=ok[t, out].sum(),
                               stay_force=net[stay].sum(), out_force=net[out].sum(),
                               left=net[:3].sum(), right=net[3:].sum(), total=net.sum())
                    for j, leg in enumerate(LEGS):
                        rec.update({leg+"_touch":r[j, 1]>0, leg+"_load":net[j],
                                    leg+"_support":ok[t, j], leg+"_grip":r[j, 3]})
                    detail.append(rec)
                    if t-start==9:
                        rows.append(dict(**rec, flag=deficient(rec["remaining"], rec["stay_force"]),
                                         turn_start=c[i-1, 1], turn_end=c[i, 1], release=release[0] if len(release) else -1,
                                         minimum=up[start:end].min(), stable=end==start+101 and up[start:end].min()>=.8))
    return pd.DataFrame(rows), pd.DataFrame(detail)


if __name__=="__main__":
    a, d = analyze()
    a.to_csv(BASE+"restarts.csv", index=False)
    d.to_csv(BASE+"trace.csv", index=False)
    i = a[(a.seed==657014)&(a.start==1550)].iloc[0]
    print(i.to_string())
    for h in [a[a.stable], a[a.stable & (a.outgoing==i.outgoing)]]:
        print(len(h), h.flag.sum(), h[["remaining","leaving","stay_force","out_force","total","left","right","up"]].median())
    print(d[(d.seed==657014)&(d.start==1550)&d.dt.isin([-1,0,4,8,9,10,11,12,13,14,15,20,30,40,50])].iloc[:,3:12].round(3).to_string(index=False))
