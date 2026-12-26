"""Paired whole-brain spike counts for 49j. See docs/49j-activity.md.
Run from root with PYTHONPATH=src python experiments/05_learning/49j_replay.py
The network and seed selection mirror 49h. Each trial supplies all readouts.
"""
import numpy as np
import pandas as pd
from brian2 import PoissonGroup, Synapses, SpikeMonitor, Network, Hz, ms, seed
from protofly.connectome.network import build_flywire_network
from protofly.neural.lif import DEFAULT_PARAMS

KCSCALE = 5
CSP, CSM = "DM1", "DM4"
nd = pd.read_csv('data/raw/flywire/neurons.csv.gz')
cd = pd.read_csv('data/raw/flywire/connections_princeton.csv.gz')
ann = pd.read_csv('../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv', sep='\t', low_memory=False)
neurons, synapses, index, circ = build_flywire_network(nd.root_id.tolist(), nd, cd)
cls = ann.set_index('root_id')['cell_class']
typ = ann.set_index('root_id')['cell_type'].astype(str)

def idx(mask):
    return np.array([index[r] for r in ann[mask].root_id if r in index])


kc = idx(ann.cell_class == 'Kenyon_Cell')
mbon = idx(ann.cell_class == 'MBON')
post_t = circ.post_root_id.map(typ)
pre_t = circ.pre_root_id.map(typ)
pam_in = circ[pre_t.str.startswith('PAM') & (circ.post_root_id.map(cls) == 'MBON')].groupby(post_t).syn_count.sum()
PAM_TYPES = sorted(pam_in[pam_in >= 100].index)
print('PAM-compartment MBON types', PAM_TYPES)
mb_pam = idx((ann.cell_class == 'MBON') & ann.cell_type.astype(str).isin(PAM_TYPES))
mb_other = np.setdiff1d(mbon, mb_pam)
dna02 = idx(ann.cell_type == 'DNa02')
dng100 = idx(ann.cell_type == 'DNg100')
plastic = ((circ.pre_root_id.map(cls) == 'Kenyon_Cell') & post_t.isin(PAM_TYPES)).to_numpy()
pre_idx = circ.pre_index.to_numpy()
print('plastic KC->MBON connections', int(plastic.sum()), 'MBONs', len(mb_pam), 'other', len(mb_other))


sel = ann[(ann.super_class == 'sensory') & (ann.cell_class == 'olfactory') & ann.side.isin(['left', 'right'])]
glom = {g: [index[r] for r in sorted((r for r in sel[sel.cell_type == f'ORN_{g}'].root_id if r in index))[:38]] for g in (CSP, CSM)}
pgs, objs = ({}, [])
for g, t in glom.items():
    pg = PoissonGroup(len(t), rates=0 * Hz)
    sy = Synapses(pg, neurons, model='w : volt', on_pre='v_post += w')
    sy.connect(i=list(range(len(t))), j=t)
    sy.w = DEFAULT_PARAMS['w_syn'] * 250
    pgs[g] = pg
    objs += [pg, sy]
    for i in t:
        neurons.rfc[i] = 0 * ms


w = np.asarray(synapses.w_[:]).copy()
w[plastic] *= KCSCALE
synapses.w_[:] = w
mon = SpikeMonitor(neurons)
net = Network(neurons, synapses, mon, *objs)
net.store('init')

def trial(g, sd):
    w = np.asarray(synapses.w_[:]).copy()
    net.restore('init')
    synapses.w_[:] = w
    seed(sd)
    for h in pgs:
        pgs[h].rates = (100 if h == g else 0) * Hz
    net.run(1000 * ms)
    t = np.asarray(mon.t / ms)
    return np.bincount(np.asarray(mon.i)[t >= 100], minlength=len(index))


cnts = {g: [trial(g, 49000 + sd) for sd in (1, 2, 3)] for g in (CSP, CSM)}
kcset = {g: set(np.flatnonzero(sum(((c > 0).astype(int) for c in cnts[g])) >= 2)) & set(kc.tolist()) for g in (CSP, CSM)}
only = kcset[CSP] - kcset[CSM]
rng = np.random.default_rng(49)
pool = np.array(sorted(set(kc.tolist()) - kcset[CSP] - kcset[CSM]))
ctrl = set(rng.choice(pool, size=len(only), replace=False).tolist())
print('KCSCALE', KCSCALE, 'CS+-only KCs (from seeds 1-3)', len(only), flush=True)

assert len(only) == 113 and len(mb_pam) == 30
baseline = np.asarray(synapses.w_[:]).copy()
counts = []
for name, selected in (("A", set()), ("B", only), ("C", ctrl)):
    weights = baseline.copy()
    weights[plastic & np.isin(pre_idx, list(selected))] = 0
    synapses.w_[:] = weights
    for odour in (CSP, CSM):
        block = np.stack([trial(odour, sd) for sd in (49004, 49005, 49006)])
        counts.append(block)
        print(name, odour, [block[:, group].sum(axis=1).tolist()
                            for group in (mb_pam, mb_other, dna02, dng100)], flush=True)

np.savez_compressed("results/exp49j.npz",
                    counts=np.stack(counts).reshape(3, 2, 3, len(index)),
                    roots=np.array(sorted(index)), sources=mb_pam, other=mb_other,
                    steering=dna02, walking=dng100, selected=sorted(only), control=sorted(ctrl),
                    pre=pre_idx, post=circ.post_index.to_numpy(),
                    signed=circ.syn_count.to_numpy() * circ.sign.to_numpy())
