"""Audit uninterrupted withdrawal and quantify the signed input changes."""
import numpy as np
import pandas as pd
from arrival import replay
from recovery import BASE,HELD,SEEDS,CELLS,groups,walk

EPOCHS = dict(air=(10,30),strong=(30,50),gap=(50,60),weak=(60,80),
              post1=(80,100),post2=(100,120),post3=(120,140))


def bins(t,r,ids):
    return np.bincount(t[np.isin(r,ids)]//500,minlength=140)


def motor_metrics(seed,t,r,g):
    f = bins(t,r,g["DNg100"][0][0])
    active = walk(f)
    first = np.flatnonzero(active[80:])
    delay = first[0]+1 if len(first) else -1
    ok = active[10:30].any() and not active[70:80].any() and 0<delay<=20 and active[120:].sum()>=16
    return [seed,active[10:30].sum(),active[70:80].sum(),delay,*[active[k:k+20].sum() for k in (80,100,120)],ok]


def audit():
    edges = pd.read_csv(BASE+"inputs.csv")
    np.testing.assert_allclose(edges.weight_v,edges.syn_count*edges.sign*.000275,atol=1e-14)
    rows,changes,motor = [],[],[]
    for seed,order in zip(HELD,SEEDS):
        g = groups(order)
        with np.load(BASE+str(seed)+".npz") as f, np.load(f"docs/phase2-a25-{seed}.npz") as ref:
            r,t = f["root"],f["t"]
            mask = (t<50000)&np.isin(r,np.r_[g["DNg100"][0][0],g["DNa02"][0][0]])
            for k,v in [("root",r[mask]),("t",t[mask]),("pooled",f["pooled"][:100]),("applied",f["applied"][:100])]:
                np.testing.assert_array_equal(v,ref[k])
            assert not f["applied"][80:].any()
        motor.append(motor_metrics(seed,t,r,g))
        for label,ids in CELLS.items():
            orient = 1 if label=="DNge054" else -1
            by_source = []
            for root in ids:
                e = edges[edges.post_root_id==root]
                j = pd.Index(e.pre_root_id).get_indexer(r)
                use = (j>=0)&(t+18<70000)
                tick = t[use]+18
                ev = e.iloc[j[use]]
                mass = (ev.syn_count*ev.sign).to_numpy()
                out = replay(np.bincount(tick,mass*.275,minlength=70000))
                np.testing.assert_array_equal(out,t[r==root])
                pre = (tick>=5000)&(tick<15000)
                post = tick>=40000
                by_source.append(pd.DataFrame(dict(source=ev.source.to_numpy(),recurrent=ev.pre_root_id.isin(ids).to_numpy(),
                                                   change=orient*mass*(post/3-pre))))
                for name,(a,b) in EPOCHS.items():
                    m = mass[(tick>=a*500)&(tick<b*500)]
                    rows.append([seed,label,root,name,((out>=a*500)&(out<b*500)).sum(),m[m>0].sum(),m[m<0].sum()])
            diff = pd.concat(by_source).groupby(["source","recurrent"]).change.sum().reset_index()
            diff["total"] = diff.change.sum()
            diff["seed"],diff["target"] = seed,label
            changes.append(diff)
    d = pd.concat(changes,ignore_index=True)
    tab = d.pivot(index=["target","source","recurrent"],columns="seed",values="change").fillna(0)
    tab.columns = [str(x) for x in tab.columns]
    tab["minimum"] = tab.min(axis=1)
    tab = tab.reset_index()
    totals = d.groupby(["target","seed"]).total.first()
    tab["flag"] = tab.source!="untyped"
    for seed in HELD:
        total = tab.target.map(totals.xs(seed,level="seed"))
        tab["flag"] &= (total>0)&(tab[str(seed)]>=.2*total)
    return (pd.DataFrame(rows,columns="seed target root epoch spikes positive negative".split()),
            tab.sort_values(["target","minimum"],ascending=[True,False]).reset_index(drop=True),
            pd.DataFrame(motor,columns="seed air stopped_interval first_bin post1 post2 post3 passed".split()))


if __name__=="__main__":
    a,b,c = audit()
    for k,d in zip(["summary","rank","motor"],[a,b,c]):
        d.to_csv(BASE+k+".csv",index=False)
    print(a.groupby(["seed","target","epoch"])[["spikes","positive","negative"]].sum())
    print(b.groupby("target").head(7).round(1).to_string(index=False),c,b.groupby("target")[["625001","625002"]].sum(),sep="\n")
