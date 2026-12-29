"""A09 matched interventions with feedback through the full connectome."""
import numpy as np
import pandas as pd
from matched import SEEDS,TYPES,groups,pairs

MODES = {"intact":[],"CB0564":["CB0564"],"six":TYPES}


def simulate(seed,sensory=False,gate=False):
    import brian2 as b
    from protofly.connectome.network import build_flywire_network
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    n,s,index,c = build_flywire_network(nd.root_id.tolist(),nd,cd)
    roots = np.array(sorted(index))
    g = groups(seed)
    ids = np.concatenate([p.ravel() for p,_ in g.values()])
    with np.load(f"docs/phase2-a06-{seed}.npz") as f:
        keep = f["tick"]<5000
        tick,stream = f["tick"][keep],f["stream"][keep]
    stim = b.SpikeGeneratorGroup(15,stream,tick*.1*b.ms,sorted=True)
    links = b.Synapses(stim,n,on_pre="v_post += 68.75*mV")
    links.connect(i=np.repeat(np.arange(15),2),j=np.searchsorted(roots,pairs(seed).ravel()))
    spikes,pulses = b.SpikeMonitor(n),b.SpikeMonitor(stim)
    net = b.Network(n,s,stim,links,spikes,pulses)
    if sensory:
        from odour import population,train
        orns,nl = population(roots)
        odor = b.SpikeGeneratorGroup(len(orns),[],[]*b.ms)
        syn = b.Synapses(odor,n,on_pre="v_post += 68.75*mV")
        syn.connect(i=np.arange(len(orns)),j=np.searchsorted(roots,orns))
        probe = b.SpikeMonitor(odor)
        net.add(odor,syn,probe)
    net.store()
    original = s.w_[:].copy()
    edges = pd.read_csv("docs/phase2-a04-inputs.csv")
    direct = c[c.post_root_id.isin(g["DNa02"][0][0])].set_index(["pre_root_id","post_root_id"],drop=False)
    direct["offset"] = c.index[c.post_root_id.isin(g["DNa02"][0][0])]
    if gate:
        assert sensory
        ge = [720575940622161366,720575940620541099]
        ids = np.r_[ids,ge]
        rows = c.pre_root_id.isin(ge)&c.post_root_id.isin(g["DNg100"][0][0])
        cuts = np.flatnonzero(rows)
        assert len(cuts)==4 and (original[cuts]<0).all()
    del c,cd,nd
    cases = ([(name,side) for name in ["intact","six"] for side in ["left","right"]]
             if sensory else [(name,None) for name in MODES])
    if gate:
        cases = [("intact",side) for side in ["left","right"]]
    for name,side in cases:
        types = MODES[name]
        net.restore()
        np.testing.assert_array_equal(s.w_[:],original)
        sub = edges[edges.cell_type.isin(types)]
        idx = np.array([direct.loc[(a,b),"offset"] for a,b in zip(sub.pre_root_id,sub.post_root_id)],dtype=int)
        assert len(idx)==2*len(types)
        np.testing.assert_allclose(original[idx],sub.weight_v)
        if len(idx):
            s.w_[idx] = 0.
        np.testing.assert_array_equal(np.flatnonzero(s.w_[:]!=original),np.sort(idx))
        path = f"docs/phase2-a09-{seed}-{name}.npz"
        extra = {}
        if sensory:
            ot,oi = train(seed,len(orns),nl,side)
            odor.set_spikes(oi,ot*.1*b.ms,sorted=True)
            path = f"docs/phase2-a10-{seed}-{name}-{side}.npz"
            extra = dict(ot=ot,oi=oi,orns=orns,nl=nl)
        if gate:
            net.run(500*b.ms,namespace={})
            s.w_[cuts] = 0.
            np.testing.assert_array_equal(np.flatnonzero(s.w_[:]!=original),cuts)
            extra.update(ge=ge,weights=original[cuts],pre=roots[s.i[:][cuts]],post=roots[s.j[:][cuts]])
            path = f"docs/phase2-a11-{seed}-{side}.npz"
            net.run(500*b.ms,namespace={})
        else:
            net.run(b.second,namespace={})
        np.testing.assert_array_equal(pulses.i[:],stream)
        np.testing.assert_array_equal(np.rint(pulses.t[:]/b.defaultclock.dt),tick)
        if sensory:
            np.testing.assert_array_equal(probe.i[:],oi)
            np.testing.assert_array_equal(np.rint(probe.t[:]/b.defaultclock.dt),ot)
        r = roots[spikes.i[:]]
        t = np.rint(spikes.t[:]/b.defaultclock.dt).astype(int)
        keep = np.isin(r,ids)
        np.savez_compressed(path,**extra,root=r[keep],t=t[keep],
                            total=np.bincount(t//500,minlength=20),cut=sub.pre_root_id.to_numpy())
        print(seed,name,len(t),flush=True)


if __name__=="__main__":
    import sys
    simulate(int(sys.argv[1]),"--odour" in sys.argv,"--gate" in sys.argv)
