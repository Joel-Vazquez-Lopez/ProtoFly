"""A42 paired comparison. Signs are oriented to the actual high antenna."""
import numpy as np
import pandas as pd
from recovery import generate,groups,SEEDS as ORDERS
from fresh import schedule
from replication import SEEDS
from recovery_report import bins,motor_metrics


def audit():
    d = pd.read_csv("docs/phase2-a39-summary.csv").set_index(["seed","gain"])
    rows = []
    for seed in SEEDS:
        g = groups(ORDERS[(seed-1)%2])
        ref = d.loc[seed,.25]
        with np.load(f"docs/phase2-a42-{seed}-0.25.npz") as f, np.load(f"docs/phase2-a39-{seed}-0.25.npz") as b:
            r,t = f["root"],f["t"]
            assert f["gain"]==.25 and f["scope"]==3395 and t.max()<70000
            n,nl = int(f["n"]),int(f["nl"])
            tick,stream = generate(seed,n,nl,reverse=True)
            t0,i0 = generate(seed,n,nl)
            np.testing.assert_array_equal(tick[tick<15000],t0[t0<15000])
            np.testing.assert_array_equal(stream[tick<15000],i0[t0<15000])
            np.testing.assert_array_equal(np.bincount(tick//500,minlength=140),f["applied"])
            assert not f["applied"][80:].any()
            for k in ["t","root"]:
                np.testing.assert_array_equal(f[k][t<15000],b[k][b["t"]<15000])
            np.testing.assert_array_equal(f["pooled"][:30],b["pooled"][:30])
        l,h = [bins(t,r,[root]) for root in g["DNa02"][0][0]]
        y = np.clip(.4*(l-h),-1,1)
        signed = {}
        for a,z,kind,old_side in schedule(seed):
            if old_side:
                ii = stream[(tick>=a*500)&(tick<z*500)]-15
                assert -old_side*((ii<nl).sum()/nl-(ii>=nl).sum()/(n-nl))>0
                signed[kind,-old_side] = round(y[a:z].sum(),8)
        m = motor_metrics(seed,t,r,g)
        m[-1] = m[-1] and m[1]>=12
        left,right,wl,wr = [signed[k,j] for k in ["strong","weak"] for j in [1,-1]]
        prior = ref.left-ref.right
        contrast = left-right
        shift = (contrast-prior)*(1 if seed%2==0 else -1)
        rows.append([*m,left,right,wl,wr,prior,contrast,shift,ref.post3,ref.restart and ref.steering,
                     m[-1] and left>0>right,wl>0>wr])
    a = pd.DataFrame(rows,columns=("seed air before first_bin post1 post2 post3 restart left right weak_l weak_r "
                                   "original_contrast reversed_contrast left_first_minus_right_first original_final "
                                   "original_ok reversed_ok weak_ok").split())
    a["both"] = a.original_ok&a.reversed_ok
    shift = a.left_first_minus_right_first.round(8)
    return a,bool(a.both.sum()>=6),bool(max((shift>=2).sum(),(shift<=-2).sum())>=6)


if __name__=="__main__":
    d,robust,order = audit()
    print(d.round(3).to_string(index=False),robust,order)
    d.to_csv("docs/phase2-a42-summary.csv",index=False)
