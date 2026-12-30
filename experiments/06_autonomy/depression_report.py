"""A49. Audit the four synapses and simultaneous forward and steering commands."""
import numpy as np
import pandas as pd
from local_report import audit as previous
from recovery import GE, groups, SEEDS as ORDERS, walk
from adapt_screen import F
from recovery_report import bins

BASE = "docs/phase2-a49-"


def verify(f,edges):
    pairs = list(zip(f["pre"],f["post"]))
    assert len(pairs)==4 and set(pairs)=={(i,j) for i in GE for j in F}
    root,t = f["root"],f["t"]
    total,actual = 0.,0.
    for k,pair in enumerate(pairs):
        w = edges.loc[pair,"weight_v"]
        assert w<0
        np.testing.assert_allclose(f["initial"][k],w,atol=1e-14,rtol=0)
        times = t[root==pair[0]]+18
        last,x,delivered = 0,1.,0.
        for tick in times[times<70000]:
            x = 1-(1-x)*np.exp(-(tick-last)/800.)
            delivered += x
            if 15000<=tick<25000:
                total -= w
                actual -= w*x
            last,x = tick,.4*x
        np.testing.assert_allclose([f["delivered"][k],f["available"][k]],[delivered,x],atol=1e-10,rtol=1e-10)
    return actual/total if total else np.nan


def audit(population="depression",base=BASE,verify_record=verify):
    d,gates = previous(population)
    edges = pd.read_csv("docs/phase2-a28-inputs.csv").set_index(["pre_root_id","post_root_id"])
    paths = pd.read_csv("docs/phase2-a48-paths.csv")
    ref = paths[paths.path=="intact"].set_index(["sequence","seed"])
    rows = []
    for row in d.itertuples():
        g = groups(ORDERS[(row.seed-1)%2])
        with np.load(f"{base}{row.sequence}-{row.seed}-0.25.npz") as f:
            fraction = verify_record(f,edges)
            t,r = f["t"],f["root"]
        x = bins(t,r,F)
        active = walk(x)
        assert active[70:80].sum()==row.before and active[10:30].sum()==row.air
        l,h = [bins(t,r,[root]) for root in g["DNa02"][0][0]]
        direction = np.repeat([1,-1],10) * (1 if (row.seed%2==1)==(row.sequence=="a39") else -1)
        good = (l-h)[30:50]*direction>0
        w = active[30:50]
        air,cue = x[10:30].sum(),x[30:50].sum()
        baseline = ref.loc[row.sequence,row.seed]
        rows.append([air,cue,w.sum(),good.sum(),(w&good).sum(),baseline.cue_walk,baseline.joint,
                     fraction,w.sum()>=16 and cue>=.7*air,cue>1.5*air])
    extra = pd.DataFrame(rows,columns=("air_spikes cue_spikes cue_walk correct joint reference_walk "
                                       "reference_joint fraction restored overshoot").split())
    d = pd.concat([d,extra],axis=1)
    for name,value,limit in [("forward_"+tag,d[d.sequence==tag].restored.sum(),6) for tag in ("a39","a42")]+[("joint",d.joint.sum(),160)]:
        gates.loc[len(gates)] = [name,value,limit,value>=limit]
    return d,gates


if __name__=="__main__":
    d,gates = audit()
    for name,frame in [("summary",d),("gates",gates)]:
        frame.to_csv(BASE+name+".csv",index=False)
    print(gates.to_string(index=False))
    print(d[["seed","sequence","air","before","first_bin","post3","cue_walk","joint","fraction","overshoot"]].round(3).to_string(index=False))
    print(d[["cue_walk","correct","joint","reference_walk","reference_joint","overshoot"]].sum())
