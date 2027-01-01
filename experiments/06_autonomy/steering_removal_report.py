"""A104. Verify gait inputs, then score isolated turn branches."""
import numpy as np
import pandas as pd
from steering_removal import BASE, SEEDS, path, schedule


def check(a,b):
    np.testing.assert_allclose(a,b,rtol=0,atol=1e-7,equal_nan=False)


def analyze(data,fade=False):
    ref = pd.read_csv("docs/phase2-a103-turns.csv").set_index(["seed","epoch"])
    windows = pd.read_csv("docs/phase2-a103-windows.csv").groupby(["seed","epoch"])
    rows = []
    with np.load("docs/phase2-a81-memory.npz") as archive:
        for seed in SEEDS:
            f = data[seed]
            poses,control,up = [archive[f"{seed}_memory_{k}"] for k in ("poses","control","up")]
            for j,(i,z,side,*_) in enumerate(schedule(seed)[1:-2],1):
                r = ref.loc[(seed,j)]
                w = windows.get_group((seed,j))
                assert r.side==side
                row = dict(seed=seed,epoch=j,side=side,correct=r.correct,sent=r.sent,
                           opposed=r.opposed,walking_ms=r.walking_ms)
                for arm in ("original","zero"):
                    p,c,u,s = [f[f"{i}_{arm}_{k}"] for k in ("poses","control","up","sent")]
                    assert all(np.isfinite(x).all() for x in (p,c,u,s))
                    check(p[0],poses[i])
                    check(p[:,1],poses[i:z+1,1])
                    check(c[:,[0,1,3]],control[i:z,[0,1,3]])
                    check(u[0],up[i*50-1])
                    if arm=="original" or not r.walking_ms:
                        check(p,poses[i:z+1])
                        check(c,control[i:z])
                        check(u,up[i*50-1:z*50])
                    assert len(s)==r.walking_ms*10
                    if arm=="zero":
                        if fade:
                            x = np.minimum(np.arange(1,len(s)+1)/500,1.)
                            expected = f[f"{i}_original_sent"]*(1-3*x**2+2*x**3)
                            np.testing.assert_allclose(s,expected,rtol=0,atol=1e-10)
                            if r.walking_ms>=100:
                                end = np.flatnonzero(c[:,3])[0]+1
                                row["post_right"] = -np.diff(np.unwrap(p[end:,5])).sum()
                        else:
                            assert not s.any()
                    else:
                        check(side*s.reshape(-1,500).sum(1)*.1,w.loc[w.state!="stop","sent"])
                    row[arm] = side*np.diff(np.unwrap(p[:,5])).sum()
                    row[arm+"_up"] = u.min()
                    row[arm+"_jump"] = c[:,2].max()
                check(row["original"],r.yaw)
                assert (row["original"]>0)==r.correct
                rows.append(row)
    t = pd.DataFrame(rows)
    assert len(t)==135 and t.correct.sum()==115
    t["effect"] = t.original-t.zero
    t["rightward"] = -t.side*t.zero
    t["unstable"] = t[["zero_up","original_up"]].min(axis=1)<.8
    t["zero_correct"] = t.zero>0
    t["larger_jump"] = t.zero_jump>t.original_jump+1e-8
    left = t[(t.side==1)&~t.correct&t.opposed]
    right = t[(t.side==-1)&~t.correct&(t.sent<=0)]
    assert len(left)==8 and len(right)==7
    gates = []
    for name,g,sign,n,h in [("left_help",left,1,6,5),("left_harm",left,-1,6,5),
                             ("right_harm",right,-1,5,4)]:
        hit = g[sign*g.effect>=.05]
        passed = len(hit)>=n and hit.seed.nunique()>=h and sign*g.effect.median()>=.05
        gates.append([name,len(g),len(hit),hit.seed.nunique(),g.effect.median(),
                      g.unstable.sum(),passed and not g.unstable.any()])
    histories = t.groupby("seed").rightward.median().reset_index()
    bias = t.groupby("side").rightward.median().to_frame().reset_index()
    bias["positive_histories"] = (histories.rightward>0).sum()
    bias["passed"] = bias.rightward.min()>=.05 and (histories.rightward>0).sum()>=12 and not t.unstable.any()
    summary = t.groupby(["side","correct"]).agg(n=("seed","size"),zero_correct=("zero_correct","sum"),
        unstable=("unstable","sum"),larger_jump=("larger_jump","sum"),
        **{k:(k,"median") for k in ["original","zero","effect","original_jump","zero_jump"]}).reset_index()
    return dict(turns=t,summary=summary,histories=histories,bias=bias,
                gates=pd.DataFrame(gates,columns="test n hits histories effect unstable passed".split()))


if __name__=="__main__":
    data = {}
    for seed in SEEDS:
        with np.load(path(104,seed,"removal")) as f:
            data[seed] = dict(f)
    frames = analyze(data)
    np.savez_compressed(BASE+"body.npz",**{f"{s}_{k}":v for s in SEEDS for k,v in data[s].items()})
    for key,d in frames.items():
        d.to_csv(BASE+key+".csv",index=False)
        if key in ("summary","bias","gates"):
            print(d.to_string(index=False))
