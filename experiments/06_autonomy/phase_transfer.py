"""A89. Separate isolated fork results from continuous schedule changes."""
import numpy as np
import pandas as pd
from sensory_phase_report import BASE, switches
from noisy import SEEDS, schedule


def analyze():
    selected = pd.read_csv("docs/phase2-a86-turns.csv").query("source==81").set_index(["seed","epoch"])
    pairs = pd.read_csv(BASE+"paired.csv").set_index(["seed","epoch"])
    rows = []
    with np.load(BASE+"body.npz") as b, np.load("docs/phase2-a81-memory.npz") as a:
        for seed in SEEDS:
            k = f"{seed}_memory_"
            x,_ = switches(seed)
            first = next(iter(np.flatnonzero(x)),240)
            for name,end in [("poses",first+1),("control",first)]:
                np.testing.assert_allclose(a[k+name][:end],b[k+name][:end],atol=1e-7,rtol=0)
            walk = b[k+"control"][:,3].astype(bool)
            poses = b[k+"poses"]
            up = b[k+"up"]
            for j,(i,z,side,*_) in enumerate(schedule(seed)[:-2]):
                if not j:
                    continue
                q = pairs.loc[seed,j]
                in_set = (seed,j) in selected.index
                gain = in_set and selected.loc[(seed,j),"gain"]
                if in_set:
                    assert abs(selected.loc[(seed,j),"native_yaw"]-q.before)<1e-7
                sw = np.flatnonzero(x[i:z])
                assert len(sw)==q.switches
                start = next(iter(np.flatnonzero(walk[i:z])),-1)
                moment = sw[0] if len(sw) else -1
                when = "none" if moment<0 else "first" if moment==start else "later"
                prior = x[:i].sum()
                delta = np.max(abs(a[k+"poses"][i,2:]-poses[i,2:]))
                matched = delta<=1e-7 and prior%2==0 and len(sw)==1 and when=="first"
                rows.append([seed,j,side,in_set,gain,prior,prior%2,start,moment,when,len(sw),delta,matched,
                             up[:50*z].min()>=.8,q.before,q.after,q.change])
    d = pd.DataFrame(rows,columns=("seed epoch side selected isolated_gain prior shifted first_walk switch_window "
                      "timing switches pose_error matched stable before after change").split())
    h = d[d.selected]
    assert len(d)==135 and len(h)==43 and h.isolated_gain.sum()==3
    criteria = [("retained",((h.change==1)&h.isolated_gain&h.stable).sum(),2),
                ("other_losses",((h.change==-1)&~h.isolated_gain).sum(),1),("unstable",(~h.stable).sum(),0)]
    g = pd.DataFrame(criteria,columns=["criterion","observed","threshold"])
    g["passed"] = [v>=t if i==0 else v<=t for i,(_,v,t) in enumerate(criteria)]
    return dict(turns=d,gates=g)


if __name__=="__main__":
    f = analyze()
    for name,d in f.items():
        d.to_csv("docs/phase2-a89-"+name+".csv",index=False)
    t = f["turns"]
    print(f["gates"])
    print(t[t.isolated_gain].to_string(index=False))
    print(t.groupby(["timing","side","change"]).size().unstack(fill_value=0))
    print(t.groupby([t.prior>0,"change"]).size().unstack(fill_value=0))
    print(t[t.selected].groupby("change").size(),t.matched.sum())
