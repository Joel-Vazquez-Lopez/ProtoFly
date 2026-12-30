"""A48. Strong-cue spike and contact accounting with fixed upstream activity."""
import numpy as np
import pandas as pd
from adapt_screen import F, BE, CB, GE, N, inputs, loop, neuron
from recovery import walk, groups, SEEDS as ORDERS
from replication import SEEDS

BASE = "docs/phase2-a48-"
START, END = 15000, 25000


def current(arr, edges, target, omit, replace=None):
    tick,e = arr
    keep = ~((tick>=START)&(tick<END)&e.pre_root_id.isin(omit).to_numpy())
    mass = (e.syn_count*e.sign).to_numpy()
    if replace:
        keep &= ~e.pre_root_id.isin(replace).to_numpy()
    x = np.bincount(tick[keep],weights=mass[keep],minlength=N)
    if replace:
        for edge in edges[edges.post_root_id==target].itertuples():
            if edge.pre_root_id in replace:
                t = replace[edge.pre_root_id]+18
                np.add.at(x,t[t<N],edge.syn_count*edge.sign)
    return x*.275


def run(edges,tag,seed):
    steer = groups(ORDERS[(seed-1)%2])["DNa02"][0][0].tolist()
    actual,arr = inputs(edges,seed,BE+F+steer+GE+CB,BASE+tag+"-")
    with np.load(f"docs/phase2-{tag}-{seed}-0.25.npz") as f:
        for r,v in actual.items():
            np.testing.assert_array_equal(v,f["t"][f["root"]==r])
    def counts(t):
        return np.bincount(t//500,minlength=140)
    left,right = [counts(actual[r]) for r in steer]
    direction = np.repeat([1,-1],10) * (1 if (seed%2==1)==(tag=="a39") else -1)
    signed = (left-right)[30:50]*direction
    links = edges[edges.pre_root_id.isin(F)&edges.post_root_id.isin(F)].set_index("pre_root_id").loc[F]
    np.testing.assert_array_equal(links.post_root_id,F[::-1])
    assert (links.sign==1).all()
    rows,sources,paths = [],[],[]
    for label,ids in [("DNbe003",BE),("DNg100",F)]:
        for epoch,start in [("air",5000),("strong",START)]:
            for cell in ids:
                tick,e = arr[cell]
                selected = e[(tick>=start)&(tick<start+10000)]
                mass = selected.syn_count*selected.sign
                t = actual[cell]
                rows.append([tag,seed,label,cell,epoch,((t>=start)&(t<start+10000)).sum(),
                             mass.clip(lower=0).sum(),-mass.clip(upper=0).sum()])
                for source,value in mass.groupby(selected.source).sum().items():
                    sources.append([tag,seed,label,cell,epoch,source,value])
    for name in ["intact","direct","indirect","both"]:
        indirect = GE+CB if name in ("indirect","both") else []
        direct = GE if name in ("direct","both") else []
        be = {r:neuron(current(arr[r],edges,r,indirect)) for r in BE}
        x = [current(arr[r],edges,r,direct,be|{i:np.array([],dtype=int) for i in F}) for r in F]
        out = loop(x,links.syn_count.to_numpy()*.275)
        for r,t in (be|dict(zip(F,out))).items():
            ref = actual[r]
            np.testing.assert_array_equal(t[t<START],ref[ref<START])
            if name=="intact":
                np.testing.assert_array_equal(t,ref)
        spikes = counts(np.concatenate(out))
        active = walk(spikes)
        air,cue = spikes[10:30].sum(),spikes[30:50].sum()
        w = active[30:50]
        paths.append([tag,seed,name,air,cue,active[10:30].sum(),w.sum(),
                      counts(np.concatenate(list(be.values())))[30:50].sum(),
                      (signed>0).sum(),(w&(signed>0)).sum(),w.sum()>=16 and cue>=.7*air])
    return rows,sources,paths


def audit():
    edges = pd.read_csv("docs/phase2-a33-inputs.csv")
    data = [run(edges,tag,seed) for tag in ("a39","a42") for seed in SEEDS]
    columns = ["sequence seed target cell epoch spikes positive inhibition",
               "sequence seed target cell epoch source mass",
               "sequence seed path air_spikes cue_spikes air_walk cue_walk be_spikes correct joint restored"]
    cells,sources,paths = [pd.DataFrame(sum(items,[]),columns=c.split()) for items,c in zip(zip(*data),columns)]
    shifts = sources.groupby(["target","source","epoch"]).mass.sum().unstack(fill_value=0)/16
    shifts["change"] = shifts.strong-shifts.air
    return cells,shifts.sort_values("change").reset_index().rename_axis(columns=None),paths


if __name__=="__main__":
    cells,shifts,paths = audit()
    for name,d in zip(["cells","shifts","paths"],[cells,shifts,paths]):
        d.to_csv(BASE+name+".csv",index=False)
    for target,g in cells.groupby("target"):
        totals = g.groupby(["sequence","seed","epoch"])[["positive","inhibition","spikes"]].sum()
        a,b = [totals.xs(k,level="epoch") for k in ("air","strong")]
        print(target,a.mean().to_dict(),b.mean().to_dict())
        print("inhibition",((b.inhibition>a.inhibition)&(b.positive-b.inhibition<a.positive-a.inhibition)).sum(),
              "loss",(b.positive<a.positive*.5).sum())
        s = shifts[shifts.target==target]
        print(pd.concat([s.head(4),s.tail(3)]).to_string(index=False))
    ref = paths[paths.path=="intact"]
    print("suppressed",((ref.cue_spikes<ref.air_spikes*.5)&(ref.cue_walk<=5)).sum())
    print(paths.groupby(["path","sequence"]).sum(numeric_only=True).to_string())
