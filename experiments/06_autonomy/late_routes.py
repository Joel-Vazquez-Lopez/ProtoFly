"""Intervene after the matched histories have developed a bias."""
import sys
import numpy as np
import pandas as pd
from matched import groups,pairs,SEEDS
from recurrent_report import counts

MODES = ["intact","direct","upstream","both"]


def routes(mode):
    rows = []
    for label,tag in [("direct","04"),("upstream","13")]:
        e = pd.read_csv(f"docs/phase2-a{tag}-inputs.csv")
        if mode in (label,"both"):
            rows.extend(e[e.cell_type=="CB0564"].itertuples())
    assert len(rows)==[0,2,2,4][MODES.index(mode)]
    return rows


def simulate(seed,tag="a15",modes=MODES,select=routes):
    import brian2 as b
    from protofly.connectome.network import build_flywire_network
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    n,s,index,c = build_flywire_network(nd.root_id.tolist(),nd,cd)
    roots = np.array(sorted(index))
    ids = np.concatenate([p.ravel() for p,_ in groups(seed).values()])
    with np.load(f"docs/phase2-a06-{seed}.npz") as f:
        keep = f["tick"]<5000
        tick,stream = f["tick"][keep],f["stream"][keep]
    stim = b.SpikeGeneratorGroup(15,stream,tick*.1*b.ms,sorted=True)
    links = b.Synapses(stim,n,on_pre="v_post += 68.75*mV")
    links.connect(i=np.repeat(np.arange(15),2),j=np.searchsorted(roots,pairs(seed).ravel()))
    spikes,pulses = b.SpikeMonitor(n),b.SpikeMonitor(stim)
    net = b.Network(n,s,stim,links,spikes,pulses)
    original = s.w_[:].copy()
    offsets = {}
    for row in select(modes[-1]):
        pos, = np.flatnonzero((c.pre_root_id==row.pre_root_id)&(c.post_root_id==row.post_root_id))
        assert original[pos]!=0 and np.isclose(original[pos],row.weight_v)
        offsets[row.pre_root_id,row.post_root_id] = pos
    del nd,cd,c
    net.run(500*b.ms,namespace={})
    net.store()
    for mode in modes:
        net.restore()
        keys = [(row.pre_root_id,row.post_root_id) for row in select(mode)]
        cuts = sorted(offsets[k] for k in keys)
        if cuts:
            s.w_[np.array(cuts)] = 0.
        np.testing.assert_array_equal(np.flatnonzero(s.w_[:]!=original),cuts)
        net.run(500*b.ms,namespace={})
        np.testing.assert_array_equal(pulses.i[:],stream)
        np.testing.assert_array_equal(np.rint(pulses.t[:]/b.defaultclock.dt),tick)
        r = roots[spikes.i[:]]
        t = np.rint(spikes.t[:]/b.defaultclock.dt).astype(int)
        keep = np.isin(r,ids)
        np.savez_compressed(f"docs/phase2-{tag}-{seed}-{mode}.npz",root=r[keep],t=t[keep],edges=np.array(keys))
        print(seed,mode,len(r),flush=True)


def audit(tag="a15",modes=MODES,select=routes):
    rows = []
    for seed in SEEDS:
        g = groups(seed)
        gaps = []
        for mode in modes:
            with np.load(f"docs/phase2-{tag}-{seed}-{mode}.npz") as f:
                r,t = f["root"],f["t"]
                np.testing.assert_array_equal(f["edges"],[(x.pre_root_id,x.post_root_id) for x in select(mode)])
            with np.load(f"docs/phase2-a09-{seed}-intact.npz") as h:
                end = 10000 if mode=="intact" else 5000
                for k,v in [("root",r),("t",t)]:
                    np.testing.assert_array_equal(v[t<end],h[k][h["t"]<end])
            l,right = counts(r,t,g["DNa02"][0])[:,10:]
            u,v = counts(r,t,g["DNg75"][0])[:,10:].sum(1)
            forward = counts(r,t,g["DNg100"][0])[:,10:].sum()
            target = np.clip(.4*(l-right),-1,1).sum()
            gap = (l-right).sum()
            gaps.append(gap)
            value = np.array([abs(gap),abs(target),l.sum()+right.sum(),forward])
            if mode=="intact":
                base = value
            a,b,c,d = value/base
            rows.append([seed,mode,l.sum(),right.sum(),u,v,forward,target,1-a,1-b,c,d,
                         a<=.85,a<=.5 and b<=.5 and min(c,d)>=.7])
        for row in rows[-4:]:
            row.append(gaps[3]-gaps[2]-gaps[1]+gaps[0])
    return pd.DataFrame(rows,columns=("seed mode left right g75_l g75_r forward target gap_drop target_drop "
                                      "steer_retained walk_retained contributes sufficient interaction").split())


if __name__=="__main__":
    if sys.argv[1]=="score":
        a = audit()
        print(a.round(3).to_string(index=False))
        a.to_csv("docs/phase2-{tag}-summary.csv",index=False)
    else:
        simulate(int(sys.argv[1]))
