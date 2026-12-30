"""Fresh bilateral histories. The decoder only receives motor and pooled antennal counts."""
import sys
import numpy as np
import pandas as pd
from matched import groups,pairs,SEEDS
from odour import population
from calibrate import compare,SteeringCalibration
from command_replay import replay

FRESH = [622001,622002]
HELD = [625001,625002]
BASE = "docs/phase2-a22-"


def schedule(seed):
    first = 1 if seed in (FRESH[0],HELD[0],637001,639001,639003,639005,639007) else -1
    return [(0,30,"air",0),(30,40,"strong",first),(40,50,"strong",-first),
            (50,60,"gap",0),(60,70,"weak",-first),(70,80,"weak",first),(80,100,"return",0)]


def generate(seed,n,nl,reverse=False):
    rng = np.random.default_rng(seed)
    t,i = np.where(rng.random((5000,15))<.005)
    trials = []
    for start,end,kind,sign in schedule(seed):
        if sign:
            sign = -sign if reverse else sign
            mean,delta = (60,40) if kind=="strong" else (50,10)
            hz = mean+sign*delta*np.where(np.arange(n)<nl,1,-1)
            tt,ii = np.where(rng.random(((end-start)*500,n))<hz/10000)
            assert sign*((ii<nl).sum()/nl-(ii>=nl).sum()/(n-nl))>0
            trials.append((tt+start*500,ii+15))
    return np.concatenate([t]+[x[0] for x in trials]),np.concatenate([i]+[x[1] for x in trials])


def simulate(seed,trace=False):
    import brian2 as b
    from protofly.connectome.network import build_flywire_network
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    n,s,index,c = build_flywire_network(nd.root_id.tolist(),nd,cd)
    roots = np.array(sorted(index))
    if trace:
        targets = groups(SEEDS[0])["DNg100"][0][0]
        mask = c.post_root_id.isin(targets)&(c.sign!=0)
        edges = c[mask].copy()
        edges["weight_v"] = s.w_[np.flatnonzero(mask)]
    del nd,cd,c
    held = seed in HELD
    order = SEEDS[(HELD if held else FRESH).index(seed)]
    orns,nl = population(roots)
    tick,stream = generate(seed,len(orns),nl)
    stim = b.SpikeGeneratorGroup(15+len(orns),stream,tick*.1*b.ms,sorted=True)
    links = b.Synapses(stim,n,on_pre="v_post += 68.75*mV")
    targets = np.r_[pairs(order).ravel(),orns]
    links.connect(i=np.r_[np.repeat(np.arange(15),2),15+np.arange(len(orns))],j=np.searchsorted(roots,targets))
    np.testing.assert_array_equal(roots[links.j[:]],targets)
    spikes,pulses = b.SpikeMonitor(n),b.SpikeMonitor(stim)
    net = b.Network(n,s,stim,links,spikes,pulses)
    net.run(5*b.second,namespace={})
    assert np.isclose(net.t/b.second,5)
    np.testing.assert_array_equal(pulses.i[:],stream)
    np.testing.assert_array_equal(np.rint(pulses.t[:]/b.defaultclock.dt),tick)
    r = roots[spikes.i[:]]
    t = np.rint(spikes.t[:]/b.defaultclock.dt).astype(int)
    g = groups(order)
    motor = np.r_[g["DNa02"][0][0],g["DNg100"][0][0]]
    keep = np.isin(r,motor)
    pooled = np.bincount(t[np.isin(r,orns)]//500,minlength=100)
    record = dict(root=r[keep],t=t[keep],pooled=pooled,nl=nl,
                        n=len(orns),applied=np.bincount(tick//500,minlength=100))
    path = ("docs/phase2-a25-" if held else BASE)+str(seed)+".npz"
    if trace:
        with np.load(path) as f:
            for k,v in record.items():
                np.testing.assert_array_equal(f[k],v)
        i = np.asarray(spikes.i[:],dtype=int)
        incoming = np.isin(i,edges.pre_index)
        np.savez_compressed(f"docs/phase2-a28-{seed}.npz",i=i[incoming],t=t[incoming])
        if seed==HELD[0]:
            edges.to_csv("docs/phase2-a28-inputs.csv",index=False)
    else:
        np.savez_compressed(path,**record)
    print(seed,len(t),pooled.sum())


def audit(controller=SteeringCalibration,seeds=FRESH,base=BASE):
    rows,windows = [],[]
    for seed,order in zip(seeds,SEEDS):
        g = groups(order)
        with np.load(base+str(seed)+".npz") as f:
            n,nl = int(f["n"]),int(f["nl"])
            tick,stream = generate(seed,n,nl)
            np.testing.assert_array_equal(f["applied"],np.bincount(tick//500,minlength=100))
            t,r,q = f["t"],f["root"],f["pooled"]/n
            assert q.shape==(100,) and t.min()>=0 and t.max()<50000
        l,right,a,b = [np.bincount(t[r==root]//500,minlength=100) for k in ["DNa02","DNg100"] for root in g[k][0][0]]
        raw,changed = compare(l,right,q,controller)
        walk = replay(a+b)
        windows.extend(zip([seed]*100,np.arange(100),l,right,a+b,walk,q,raw,changed))
        for start,end,kind,sign in schedule(seed):
            sl = slice(max(start,10),end)
            x,y = raw[sl].sum(),changed[sl].sum()
            ratio = abs(y/x) if x else np.nan
            ok = (sign*y>0 and abs(y)>=.9*abs(x)) if sign else (ratio<=.25)
            rows.append([seed,kind,sign,x,y,ratio,walk[sl].sum(),q[sl].mean(),ok])
    d = pd.DataFrame(rows,columns="seed epoch side raw adjusted ratio walking_bins sensory passed".split())
    for seed in seeds:
        for kind in ["strong","weak"]:
            mask = (d.seed==seed)&(d.epoch==kind)
            x,y = (d.loc[mask,["raw","adjusted"]].T@d.loc[mask,"side"]).values
            d.loc[mask,"contrast_ratio"] = y/x if x else np.nan
            d.loc[mask,"passed"] &= y>0 and y>=.9*x
    return d,pd.DataFrame(windows,columns="seed bin left right forward walking sensory raw adjusted".split())


if __name__=="__main__":
    if sys.argv[1]=="score":
        d,w = audit()
        print(d.round(3).to_string(index=False))
        d.to_csv(BASE+"summary.csv",index=False)
        w.to_csv(BASE+"windows.csv",index=False)
    else:
        simulate(int(sys.argv[1]),"--trace" in sys.argv)
