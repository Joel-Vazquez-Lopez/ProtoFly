"""Direct voltage contribution of CB0546 spikes at six silent PAM targets."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.signal import lfilter

ef = import_module("49zzef_live")
GAINS = (1,2,4,8,16,32,64)


def audit():
    roots = ef.ea.targets()
    e = pd.read_csv("docs/49zzeb-edges.csv")
    direct = e[e.source==roots[0]].set_index("target").loc[roots[1:]]
    paths = pd.read_csv("docs/49zzeb-paths.csv").query("joint").drop_duplicates("target").set_index("target")
    np.testing.assert_array_equal(direct.weight,paths.loc[roots[1:],"w2"])
    with np.load("docs/49zzef-replay.npz") as f:
        v = f["v"][:,1:]
        spikes = f["spikes"]
    assert not spikes[:,1:].any() and np.max(v)<=-45
    with np.load("docs/49zzea-replay.npz") as f:
        intact = f["v"][:,1:]
    a,b = np.exp(-.1/20),np.exp(-.1/5)
    kicks = np.zeros((64,10000))
    kicks[:,19:] = spikes[:,0,:-19]
    effect = lfilter([(a-b)/3],[1,-a-b,a*b],kicks)[:,None,:]*direct.weight.to_numpy()[None,:,None]*.275
    schedule = ef.schedule()
    errors = []
    for i,x in enumerate(kicks):
        pos = np.flatnonzero(x)
        assert bool(pos.size)==schedule.crossed[i]
        end = pos[0]+1 if len(pos) else 10000
        errors.append(np.max(abs(v[i,:,:end]-intact[i,:,:end]-effect[i,:,:end])))
    assert max(errors)<=1e-6
    v,base,unit = (x[:,:,1000:] for x in (v,intact,effect))
    residual = (v-unit).mean(2)
    rows,summary = [],[]
    def reliable(z):
        return z.sum()>=7 and min(z[::2].sum(),z[1::2].sum())>=3
    for (tag,run),g in schedule.groupby(["tag","run"]):
        c,t = [g[g.panel==panel].sort_values("history").index for panel in ["LB3c","LB3d"]]
        for j,root in enumerate(roots[1:]):
            delta = residual[c,j]-residual[t,j]
            gap = -45-v[c,j].max(1)
            diff = residual[c,j]-base[c,j].mean(1)
            q = unit[c,j].mean(1)
            passed = delta.mean()>=.1 and reliable(delta>0)
            for h,i in enumerate(c):
                rows.append([tag,run,root,h,errors[i],q[h],delta[h],diff[h],gap[h]])
            for gain in GAINS:
                hits,other = [(v[m,j]+(gain-1)*unit[m,j]>-45).any(1) for m in (c,t)]
                summary.append([tag,run,root,gain,q.mean(),delta.mean(),diff.mean(),passed,gap.min(),
                                sum(gap<=1),hits.sum(),other.sum(),reliable(hits) and reliable(~other)])
    return (pd.DataFrame(rows,columns="tag run root history error direct residual change gap".split()),
            pd.DataFrame(summary,columns="tag run root gain direct residual change residual_pass gap near c d passed".split()))


if __name__=="__main__":
    d,s = audit()
    print(d.error.max())
    print(s[s.gain==1].groupby("root").agg(dict(direct=["min","max"],residual=["min","max"],
          change=["min","max"],residual_pass="sum",gap="min",near="sum")).to_string())
    print(s.groupby(["root","gain"]).passed.all().unstack())
    d.to_csv("docs/49zzeg-trials.csv",index=False)
    s.to_csv("docs/49zzeg-summary.csv",index=False)
