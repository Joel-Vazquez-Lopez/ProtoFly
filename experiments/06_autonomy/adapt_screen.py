"""A33. Controlled feed-forward approximation with bilateral DNg100 recurrence."""
import sys
import pandas as pd
import numpy as np
from arrival import A,B,C
from recovery import CELLS,GE,BE,groups,SEEDS,HELD,walk
from recovery_report import motor_metrics

BASE = "docs/phase2-a33-"
CB = [720575940624710653,720575940612033253]
F = groups(SEEDS[0])["DNg100"][0][0].tolist()
N = 70000
GAIN = [0,.25,.5,1,2]
D = np.exp(-.1/1000)
E = (D-A)*1000/980


def collect(ids=CB+GE+BE+F,base=BASE):
    from protofly.connectome.network import build_flywire_network
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    n,s,index,c = build_flywire_network(nd.root_id.tolist(),nd,cd)
    e = c[c.post_root_id.isin(ids)&(c.sign!=0)].copy()
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t",usecols=["root_id","cell_type"]).set_index("root_id")
    e["source"] = e.pre_root_id.map(ann.cell_type).fillna("untyped")
    e.to_csv(base+"inputs.csv",index=False)
    for seed in HELD:
        with np.load(f"results/a32-{seed}.npz") as f:
            np.testing.assert_array_equal(f["roots"],sorted(index))
            mask = np.isin(f["i"],e.pre_index.tolist()+[index[x] for x in ids])
            np.savez_compressed(base+str(seed)+".npz",root=f["roots"][f["i"][mask]],t=f["t"][mask])


def neuron(x,gain=0):
    v = g = a = 0.
    ready = 0
    out = []
    for k,w in enumerate(x):
        if k>=ready:
            v,g = A*v+C*g-E*a,B*g+w
        a *= D
        if v>7:
            out.append(k)
            ready = k+22
            v = g = 0.
            a += gain
    return np.array(out,dtype=int)


def loop(x,weights):
    v,g,ready = [0.,0.],[0.,0.],[0,0]
    out = [[],[]]
    for k in range(N):
        for j in (0,1):
            if k>=ready[j]:
                v[j],g[j] = A*v[j]+C*g[j],B*g[j]+x[j][k]
                if v[j]>7:
                    out[j].append(k)
                    ready[j] = k+22
                    v[j] = g[j] = 0.
                    if k+18<N:
                        x[1-j][k+18] += weights[j]
    return [np.array(o,dtype=int) for o in out]


def inputs(e,seed,ids=GE+BE+CB+F,base=BASE):
    with np.load(base+str(seed)+".npz") as f:
        r,t = f["root"],f["t"]
    actual = {root:t[r==root] for root in ids}
    arrays = {}
    for root in actual:
        sub = e[e.post_root_id==root]
        j = pd.Index(sub.pre_root_id).get_indexer(r)
        mask = (j>=0)&(t+18<N)
        arrays[root] = (t[mask]+18,sub.iloc[j[mask]])
    return actual,arrays


def drive(arr,replace=None,omit=()):
    tick,e = arr
    mass = (e.syn_count*e.sign).to_numpy()
    keep = ~((tick>=40000)&e.source.isin(omit).to_numpy())
    if replace:
        keep &= ~e.pre_root_id.isin(replace.keys()).to_numpy()
    x = np.bincount(tick[keep],mass[keep],minlength=N)
    if replace:
        for edge in e[e.pre_root_id.isin(replace.keys())].drop_duplicates("pre_root_id").itertuples():
            t = replace[edge.pre_root_id]+18
            np.add.at(x,t[t<N],edge.syn_count*edge.sign)
    return x*.275


def run(e,seed):
    actual,arrays = inputs(e,seed)
    x = {root:drive(arr) for root,arr in arrays.items()}
    for root in actual:
        np.testing.assert_array_equal(neuron(x[root]),actual[root])
    rows = []
    for name,sources in [("DNge054",["AL-AST1","PLP096"]),("DNbe003",["DNge054","CB0543"])]:
        ids = CELLS[name]
        pre = sum(((actual[r]>=5000)&(actual[r]<15000)).sum() for r in ids)
        final = sum((actual[r]>=60000).sum() for r in ids)
        for omit in [[sources[0]],[sources[1]],sources]:
            n = sum((neuron(drive(arrays[r],omit=omit))>=60000).sum() for r in ids)
            rows.append([seed,name,"+".join(omit),pre,final,n,n<=final*.5 if ids==GE else n>=pre*.5])
    links = e[e.pre_root_id.isin(F)&e.post_root_id.isin(F)].set_index("pre_root_id").loc[F]
    np.testing.assert_array_equal(links.post_root_id,F[::-1])
    screen = []
    for gain in GAIN:
        generated = {r:neuron(x[r],gain) for r in GE+CB}
        be = {r:neuron(drive(arrays[r],generated)) for r in BE}
        generated.update(be)
        current = [drive(arrays[r],generated|{i:np.array([],dtype=int) for i in F}) for r in F]
        out = loop(current,links.syn_count.to_numpy()*.275)
        if not gain:
            for r,t in zip(F,out):
                np.testing.assert_array_equal(t,actual[r])
        a = walk(np.bincount(np.concatenate(out)//500,minlength=140))
        first = np.flatnonzero(a[80:])
        delay = first[0]+1 if len(first) else -1
        counts = [sum((generated[r]>=60000).sum() for r in ids) for ids in (GE,CB,BE)]
        screen.append([seed,gain,a[10:30].sum(),a[70:80].sum(),delay,a[120:].sum(),*counts])
    return rows,screen


def audit():
    e = pd.read_csv(BASE+"inputs.csv")
    direct,screen = zip(*(run(e,s) for s in HELD))
    a = pd.DataFrame(sum(direct,[]),columns="seed target omit air final counterfactual substantial".split())
    b = pd.DataFrame(sum(screen,[]),columns="seed gain air before first_bin last ge cb be".split())
    b["eligible"] = (b.air>=12)&(b.before==0)
    b["passed"] = b.eligible&b.first_bin.between(1,20)&(b["last"]>=16)
    return a,b


if __name__=="__main__":
    if "--collect" in sys.argv:
        collect()
    for k,d in zip(["direct","screen"],audit()):
        print(d.to_string(index=False))
        d.to_csv(BASE+k+".csv",index=False)
