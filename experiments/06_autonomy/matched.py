"""Matched BPN input and intact-brain spike records for A06."""
import sys
import numpy as np
import pandas as pd
from protofly.connectome.known_neurons import (
    BOLT_PROTOCEREBRAL_NEURONS as BPN, FORWARD_LOCOMOTION_DESCENDING_NEURONS as FWD,
    STEERING_DESCENDING_NEURONS as TURN)

SEEDS = [620601,620602]
TYPES = ["DNg75","CB0564","DNae005","DNa11","DNa06","LAL051"]
SIDES = ["left","right"]


def pairs(seed):
    a = []
    for group in BPN.values():
        r = group["right"]
        k = SEEDS.index(seed)
        a.extend(zip(group["left"],r[k:]+r[:k]))
    p = np.array(a)
    assert p.shape==(15,2) and len(np.unique(p))==30
    return p


def groups(seed):
    g = {"BPN":(pairs(seed),1)}
    for label,group in [("DNg100",FWD["DNg100"]),("DNa02",TURN["DNa02"])]:
        g[label] = (np.array([[group[s] for s in SIDES]]),1)
    edges = pd.read_csv("docs/phase2-a04-inputs.csv")
    for label in TYPES:
        d = edges[edges.cell_type==label].set_index("post_root_id").loc[g["DNa02"][0][0]]
        assert len(d)==2 and d.sign.nunique()==1
        g[label] = (d.pre_root_id.to_numpy()[None,:],int(d.sign.iloc[0]))
    return g


def simulate(seed):
    import brian2 as b
    from protofly.connectome.network import build_flywire_network
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    n,s,index,c = build_flywire_network(nd.root_id.tolist(),nd,cd)
    roots = np.array(sorted(index))
    assert len(n)==139255 and len(s)==3732460 and b.defaultclock.dt==.1*b.ms
    np.testing.assert_allclose(s.w_[:],c.sign*c.syn_count*.000275,atol=1e-14,rtol=0)
    del nd,cd,c
    tick,stream = np.where(np.random.default_rng(seed).random((50000,15))<.005)
    stim = b.SpikeGeneratorGroup(15,stream,tick*.1*b.ms,sorted=True)
    links = b.Synapses(stim,n,on_pre="v_post += 68.75*mV")
    links.connect(i=np.repeat(np.arange(15),2),j=np.searchsorted(roots,pairs(seed).ravel()))
    np.testing.assert_array_equal(roots[links.j[:]],pairs(seed)[links.i[:],np.tile([0,1],15)])
    spikes,pulses = b.SpikeMonitor(n),b.SpikeMonitor(stim)
    net = b.Network(n,s,stim,links,spikes,pulses)
    net.run(10*b.second,namespace={})
    assert np.isclose(net.t/b.second,10)
    np.testing.assert_array_equal(pulses.i[:],stream)
    np.testing.assert_array_equal(np.rint(pulses.t[:]/b.defaultclock.dt),tick)
    i = np.asarray(spikes.i[:],dtype=np.int32)
    t = np.rint(spikes.t[:]/b.defaultclock.dt).astype(np.int32)
    np.savez_compressed(f"results/a06-{seed}.npz",roots=roots,i=i,t=t)
    keep = np.isin(roots[i],np.concatenate([p.ravel() for p,_ in groups(seed).values()]))
    np.savez_compressed(f"docs/phase2-a06-{seed}.npz",root=roots[i[keep]],t=t[keep],
                        tick=tick,stream=stream,targets=roots[links.j[:]].reshape(15,2))
    print(seed,len(t),len(tick))


if __name__=="__main__":
    simulate(int(sys.argv[1]))
