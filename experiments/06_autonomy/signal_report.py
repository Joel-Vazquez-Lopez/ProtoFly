"""Audit signed arrivals, rates, thresholding and command saturation on paired cues."""
import numpy as np
import pandas as pd
from arrival import replay
from signal_trace import BASE,SLOTS,TYPES
from fresh import schedule
from matched import groups,SEEDS


def clipped(ticks,start,end):
    return np.bincount(ticks[(ticks>=start)&(ticks<end)]//500-start//500,minlength=10)


def analyze(seed,tag,edges):
    with np.load(f"{BASE}{seed}-{tag}.npz") as f:
        data = dict(f)
    t,r = data["t"],data["root"]
    g = groups(SEEDS[(seed-1)%2])
    with np.load(f"docs/phase2-{tag}-{seed}-0.25.npz") as f:
        np.testing.assert_array_equal(data["orn_l"]+data["orn_r"],f["pooled"])
        y = f["t"]
        q = f["root"]
    outputs = {}
    for root in g["DNa02"][0][0]:
        sub = edges[edges.post_root_id==root]
        j = pd.Index(sub.pre_root_id).get_indexer(r)
        mask = (j>=0)&(t+18<70000)
        e = sub.iloc[j[mask]]
        tick = t[mask]+18
        labels = e.cell_type.to_numpy()
        mass = (e.syn_count*e.sign).to_numpy()
        arr = np.bincount(tick,mass*.275,minlength=70000)
        out = replay(arr)
        np.testing.assert_array_equal(out,y[q==root])
        np.testing.assert_array_equal(out,t[r==root])
        outputs[root] = tick,labels,mass,arr,out
    rows = []
    for a,b,kind,sign in schedule(seed):
        if not sign:
            continue
        start,end = a*500,b*500
        side = sign if tag=="a39" else -sign
        rates = [data[k][a:b].sum()/float(data[k+"_size"])/.5 for k in ["orn_l","orn_r","pn_l","pn_r"]]
        for omit in ["intact"]+(TYPES if a==SLOTS[seed] else []):
            result = []
            for tick,labels,mass,arr,out in outputs.values():
                use = (tick>=start)&(tick<end)
                if omit!="intact":
                    modified = arr[:end].copy()
                    change = use&(labels==omit)
                    np.add.at(modified,tick[change],-mass[change]*.275)
                    out = replay(modified)
                result.append((mass[use&np.isin(labels,TYPES)].sum(),mass[use].sum(),clipped(out,start,end)))
            l,h = result
            diff = l[2]-h[2]
            rows.append([seed,tag,a,side,omit,*rates,rates[0]-rates[1],rates[2]-rates[3],l[0]-h[0],l[1]-h[1],
                         diff.sum(),round(np.clip(.4*diff,-1,1).sum(),8)])
    return rows


def audit():
    edges = pd.read_csv("docs/phase2-a04-inputs.csv")
    d = pd.DataFrame([row for seed in SLOTS for tag in ["a39","a42"] for row in analyze(seed,tag,edges)],
                     columns="seed tag slot side omit orn_l orn_r pn_l pn_r orn pn six all_inputs spikes command".split())
    idx = ["seed","slot","omit"]
    fields = ["orn","pn","six","all_inputs","spikes","command"]
    l,h = [d[d.side==side].set_index(idx) for side in (1,-1)]
    delta = l[fields]-h[fields]
    delta["left"] = l.command
    delta["right"] = h.command
    delta["correct"] = (l.command>0)&(h.command<0)
    delta = delta.reset_index()
    ref = pd.read_csv("docs/phase2-a43-summary.csv").set_index(["seed","slot"])
    for row in delta[delta.omit=="intact"].itertuples():
        expected = ref.loc[(row.seed,row.slot)]
        np.testing.assert_allclose([row.left,row.right],[expected.command_l,expected.command_r],atol=1e-8)
    return d,delta


if __name__=="__main__":
    d,delta = audit()
    d.to_csv(BASE+"rates.csv",index=False)
    delta.to_csv(BASE+"paired.csv",index=False)
    print(delta[delta.omit=="intact"].round(3).to_string(index=False))
    print(delta[delta.omit!="intact"].groupby("omit").correct.sum())
