"""Full recurrent withdrawal challenges, with no external input after 4 s."""
import sys
import numpy as np
import pandas as pd
from fresh import HELD, SEEDS, pairs, groups, generate, population
from forward_trace import GE
from command_replay import replay as walk

BE = [720575940628627867,720575940617917396]
FRESH37 = [637001,637002]
CELLS = {"DNge054":GE,"DNbe003":BE}
BASE = "docs/phase2-a32-"


def simulate(seed,gains=None,tag="a34"):
    import brian2 as b
    from protofly.connectome.network import build_flywire_network
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    n,s,index,c = build_flywire_network(nd.root_id.tolist(),nd,cd,adaptation_tau=None if gains is None else b.second)
    roots = np.array(sorted(index))
    mask = c.post_root_id.isin(GE+BE)&(c.sign!=0)
    edges = c[mask].copy()
    edges["weight_v"] = s.w_[np.flatnonzero(mask)]
    if tag in ("a37","a39"):
        c_weights = (c.sign*c.syn_count*.000275).to_numpy()
    del nd,cd,c
    if gains is None and seed==HELD[0]:
        path = "../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv"
        ann = pd.read_csv(path,sep="\t",usecols=["root_id","cell_type"]).set_index("root_id")
        edges["source"] = edges.pre_root_id.map(ann.cell_type).fillna("untyped")
        edges.to_csv(BASE+"inputs.csv",index=False)
    order = SEEDS[(seed-639001)%2] if tag=="a39" else SEEDS[(FRESH37 if tag=="a37" else HELD).index(seed)]
    orns,nl = population(roots)
    tick,stream = generate(seed,len(orns),nl)
    assert tick.max()<40000
    stim = b.SpikeGeneratorGroup(15+len(orns),stream,tick*.1*b.ms,sorted=True)
    links = b.Synapses(stim,n,on_pre="v_post += 68.75*mV")
    targets = np.r_[pairs(order).ravel(),orns]
    links.connect(i=np.r_[np.repeat(np.arange(15),2),15+np.arange(len(orns))],j=np.searchsorted(roots,targets))
    np.testing.assert_array_equal(roots[links.j[:]],targets)
    if tag in ("a37","a39"):
        np.testing.assert_allclose(s.w_[:],c_weights,rtol=0,atol=1e-14)
        del c_weights
    spikes,pulses = b.SpikeMonitor(n),b.SpikeMonitor(stim)
    net = b.Network(n,s,stim,links,spikes,pulses)
    if gains is not None:
        from adapt_screen import CB
        extras = np.array([],dtype=np.int64)
        scope = [index[r] for r in CB+GE]
        if tag in ("a36","a37","a39"):
            path = "../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv"
            ann = pd.read_csv(path,sep="\t",usecols=["root_id","cell_class"])
            scope = [index[r] for r in ann[ann.cell_class.isin(["olfactory","ALPN","ALLN"])].root_id if r in index]
            assert ann.cell_class.isin(["olfactory","ALPN","ALLN"]).sum()==3396
            assert len(set(scope))==len(scope)==3395
            upstream = pd.read_csv("docs/phase2-a35-inputs.csv")
            extras = upstream.pre_root_id.unique()
        net.store()
        for gain in gains:
            net.restore()
            assert not np.any(n.g_[:]) and not np.any(n.a_[:]) and np.allclose(n.v_[:],-.052)
            n.d_a[scope] = gain*b.mV
            assert np.count_nonzero(n.d_a_[:])==(len(scope) if gain else 0)
            net.run(7*b.second,namespace={})
            np.testing.assert_array_equal(pulses.i[:],stream)
            np.testing.assert_array_equal(np.rint(pulses.t[:]/b.defaultclock.dt),tick)
            r = roots[spikes.i[:]]
            t = np.rint(spikes.t[:]/b.defaultclock.dt).astype(int)
            if not gain and tag=="a34":
                with np.load(f"results/a32-{seed}.npz") as f:
                    np.testing.assert_array_equal(f["i"],spikes.i[:])
                    np.testing.assert_array_equal(f["t"],t)
            g = groups(order)
            ids = np.r_[g["DNa02"][0][0],g["DNg100"][0][0],GE,BE,CB,extras]
            keep = np.isin(r,ids)
            extra = {}
            if tag in ("a37","a39"):
                extra = dict(pooled=np.bincount(t[np.isin(r,orns)]//500,minlength=140),n=len(orns),nl=nl,
                             applied=np.bincount(tick//500,minlength=140),scope=len(scope))
            np.savez_compressed(f"docs/phase2-{tag}-{seed}-{gain}.npz",root=r[keep],t=t[keep],gain=gain,**extra)
            print(seed,gain,len(t),flush=True)
        return
    net.run(7*b.second,namespace={})
    np.testing.assert_array_equal(pulses.i[:],stream)
    np.testing.assert_array_equal(np.rint(pulses.t[:]/b.defaultclock.dt),tick)
    i = np.asarray(spikes.i[:],dtype=int)
    r = roots[i]
    t = np.rint(spikes.t[:]/b.defaultclock.dt).astype(int)
    np.savez_compressed(f"results/a32-{seed}.npz",roots=roots,i=i,t=t)
    g = groups(order)
    motor = np.r_[g["DNa02"][0][0],g["DNg100"][0][0]]
    keep = np.isin(r,np.r_[motor,GE,BE,np.unique(edges.pre_root_id)])
    pooled = np.bincount(t[np.isin(r,orns)]//500,minlength=140)
    applied = np.bincount(tick//500,minlength=140)
    np.savez_compressed(BASE+str(seed)+".npz",root=r[keep],t=t[keep],pooled=pooled,applied=applied)
    print(seed,len(t),flush=True)


if __name__=="__main__":
    if "--fresh" in sys.argv:
        simulate(int(sys.argv[1]),[0,.25],"a37")
    elif "--olf" in sys.argv:
        simulate(int(sys.argv[1]),[.25,.5],"a36")
    else:
        simulate(int(sys.argv[1]),[0,.25,.5] if "--adapt" in sys.argv else None)
