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


def simulate(seed,gains=None,tag="a34",trace44=False,steering_gain=0,central_class=None,trace48=False,depress=False,bilateral=False,irregular=False,noisy=False,noisy_output=None):
    import brian2 as b
    from protofly.connectome.network import build_flywire_network
    nd = pd.read_csv("data/raw/flywire/neurons.csv.gz")
    cd = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz")
    n,s,index,c = build_flywire_network(nd.root_id.tolist(),nd,cd,adaptation_tau=None if gains is None else b.second)
    roots = np.array(sorted(index))
    mask = c.post_root_id.isin(GE+BE)&(c.sign!=0)
    edges = c[mask].copy()
    edges["weight_v"] = s.w_[np.flatnonzero(mask)]
    if tag in ("a37","a39","a41","a42"):
        c_weights = (c.sign*c.syn_count*.000275).to_numpy()
    if depress:
        from depression import replace_direct
        assert tag in ("a39","a42") and gains==[.25] and not (trace44 or steering_gain or central_class)
        direct = replace_direct(n,s,c,c_weights)
    del nd,cd,c
    if gains is None and seed==HELD[0]:
        path = "../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv"
        ann = pd.read_csv(path,sep="\t",usecols=["root_id","cell_type"]).set_index("root_id")
        edges["source"] = edges.pre_root_id.map(ann.cell_type).fillna("untyped")
        edges.to_csv(BASE+"inputs.csv",index=False)
    order = SEEDS[(seed-639001)%2] if tag in ("a39","a41","a42") else SEEDS[(FRESH37 if tag=="a37" else HELD).index(seed)]
    orns,nl = population(roots)
    windows = 140
    assert not noisy or irregular
    if irregular:
        if noisy:
            from noisy import generate as fresh_events, schedule, rates, WINDOWS, BASE as noisy_base
            if noisy_output is not None:
                noisy_base = noisy_output
            windows = WINDOWS
        else:
            from irregular import generate as fresh_events, schedule
        assert bilateral and tag=="a39"
        tick,stream = fresh_events(seed,len(orns),nl)
        assert tick.max()<schedule(seed)[-1][1]*500<=(windows-20)*500
    else:
        tick,stream = generate(seed,len(orns),nl,reverse=tag=="a42")
        assert tick.max()<40000
    stim = b.SpikeGeneratorGroup(15+len(orns),stream,tick*.1*b.ms,sorted=True)
    links = b.Synapses(stim,n,on_pre="v_post += 68.75*mV")
    targets = np.r_[pairs(order).ravel(),orns]
    links.connect(i=np.r_[np.repeat(np.arange(15),2),15+np.arange(len(orns))],j=np.searchsorted(roots,targets))
    np.testing.assert_array_equal(roots[links.j[:]],targets)
    if tag in ("a37","a39","a41","a42"):
        np.testing.assert_allclose(s.w_[:],c_weights,rtol=0,atol=1e-14)
        del c_weights
    spikes,pulses = b.SpikeMonitor(n),b.SpikeMonitor(stim)
    net = b.Network(n,s,stim,links,spikes,pulses)
    if depress:
        net.add(direct)
    if bilateral:
        from bilateral_gate import install
        assert tag in ("a39","a42") and gains==[.25] and not (trace44 or steering_gain or central_class or trace48 or depress)
        update,gate_record = install(s,spikes,roots,orns,nl,windows)
        net.add(update)
    if gains is not None:
        from adapt_screen import CB
        extras = np.array([],dtype=np.int64)
        scope = [index[r] for r in CB+GE]
        if tag in ("a36","a37","a39","a41","a42"):
            path = "../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv"
            ann = pd.read_csv(path,sep="\t",usecols=["root_id","cell_class"])
            scope = [index[r] for r in ann[ann.cell_class.isin(["olfactory","ALPN","ALLN"])].root_id if r in index]
            assert ann.cell_class.isin(["olfactory","ALPN","ALLN"]).sum()==3396
            assert len(set(scope))==len(scope)==3395
            if tag=="a41":
                scope = [index[r] for r in ann[ann.cell_class.isin(["ALPN","ALLN"])].root_id if r in index]
                assert len(scope)==len(set(scope))==1114
                assert not set(scope).intersection(index[r] for r in orns)
            if central_class:
                assert tag in ("a39","a42") and not steering_gain and not trace44
                classes = ["ALLN","ALPN"] if central_class=="mixed" else [central_class]
                scope = [index[r] for cls in classes for r in ann[ann.cell_class==cls].root_id if r in index]
                assert len(scope)==len(set(scope))=={"ALLN":429,"ALPN":685,"mixed":1114}[central_class]
                assert not set(scope).intersection(index[r] for r in orns)
            upstream = pd.read_csv("docs/phase2-a35-inputs.csv")
            extras = upstream.pre_root_id.unique()
        net.store()
        for gain in gains:
            net.restore()
            assert not np.any(n.g_[:]) and not np.any(n.a_[:]) and np.allclose(n.v_[:],-.052)
            n.d_a[scope] = gain*b.mV
            assert np.count_nonzero(n.d_a_[:])==(len(scope) if gain else 0)
            if central_class=="mixed":
                assert gain==.25
                n.d_a[scope[429:]] = .20*b.mV
                np.testing.assert_allclose(n.d_a_[:][scope],np.repeat([.00025,.00020],[429,685]),rtol=1e-12,atol=0)
                for cls,subset in zip(classes,[scope[:429],scope[429:]]):
                    with np.load(f"docs/phase2-a46-{cls}-{tag}-{seed}-{gain}.npz") as f:
                        np.testing.assert_array_equal(roots[subset],f["selected"])
            if steering_gain:
                from matched import TYPES
                assert tag in ("a39","a42") and not trace44
                g = groups(order)
                extra_indices = [index[r] for k in TYPES for r in g[k][0][0]]
                assert len(set(extra_indices))==12 and not set(extra_indices).intersection(scope)
                n.d_a[extra_indices] = steering_gain*b.mV
                assert np.count_nonzero(n.d_a_[:])==3407
            net.run(windows*50*b.ms,namespace={})
            assert np.isclose(net.t/b.second,windows*.05)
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
            if tag in ("a37","a39","a41","a42"):
                extra = dict(pooled=np.bincount(t[np.isin(r,orns)]//500,minlength=windows),n=len(orns),nl=nl,
                             applied=np.bincount(tick//500,minlength=windows),scope=len(scope))
            record = f"docs/phase2-{tag}-{seed}-{gain}.npz"
            if steering_gain:
                with np.load(record) as ref:
                    np.testing.assert_array_equal(extra["applied"],ref["applied"])
                extra.update(steering_gain=steering_gain,steering_targets=roots[extra_indices])
                record = f"docs/phase2-a45-{tag}-{seed}-{gain}.npz"
            if central_class:
                with np.load(record) as ref:
                    np.testing.assert_array_equal(extra["applied"],ref["applied"])
                extra.update(selected=roots[scope],population=central_class)
                record = f"docs/phase2-a46-{central_class}-{tag}-{seed}-{gain}.npz"
                if central_class=="mixed":
                    extra["projection_gain"] = .20
                    record = f"docs/phase2-a47-{tag}-{seed}-{gain}.npz"
            if depress:
                with np.load(record) as ref:
                    np.testing.assert_array_equal(extra["applied"],ref["applied"])
                extra.update(pre=roots[direct.i[:]],post=roots[direct.j[:]],initial=direct.w_[:],
                             delivered=direct.delivered[:],available=direct.x[:])
                record = f"docs/phase2-a49-{tag}-{seed}-{gain}.npz"
            if bilateral:
                extra.update(gate_record(r,t))
                if irregular:
                    extra.update(schedule=np.array(schedule(seed)),pairing=order)
                    if noisy:
                        extra.update(hz=rates(seed))
                        record = f"{noisy_base}{seed}.npz"
                    else:
                        record = f"docs/phase2-a55-{seed}.npz"
                else:
                    with np.load(record) as ref:
                        np.testing.assert_array_equal(extra["applied"],ref["applied"])
                        changed = np.flatnonzero((extra["weights"]!=extra["initial"]).any(axis=1))
                        prefix = 500*changed[0] if len(changed) else 70000
                        for key,v in [("root",r[keep]),("t",t[keep])]:
                            np.testing.assert_array_equal(v[t[keep]<prefix],ref[key][ref["t"]<prefix])
                    record = f"docs/phase2-a51-{tag}-{seed}-{gain}.npz"
            if trace48:
                assert tag in ("a39","a42") and not (trace44 or steering_gain or central_class)
                with np.load(record) as ref:
                    np.testing.assert_array_equal(r[keep],ref["root"])
                    np.testing.assert_array_equal(t[keep],ref["t"])
                    for name,v in extra.items():
                        np.testing.assert_array_equal(v,ref[name])
                edges = pd.read_csv("docs/phase2-a33-inputs.csv")
                capture = np.isin(r,np.r_[edges.pre_root_id.unique(),ids[:10]])
                prefix = "a50" if depress else "a48"
                np.savez_compressed(f"docs/phase2-{prefix}-{tag}-{seed}.npz",root=r[capture],t=t[capture])
            elif trace44:
                from signal_trace import save_trace
                with np.load(record) as ref:
                    np.testing.assert_array_equal(r[keep],ref["root"])
                    np.testing.assert_array_equal(t[keep],ref["t"])
                    for name,v in extra.items():
                        np.testing.assert_array_equal(v,ref[name])
                save_trace(seed,tag,roots,r,t,orns,nl,g)
            else:
                np.savez_compressed(record,root=r[keep],t=t[keep],gain=gain,**extra)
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
