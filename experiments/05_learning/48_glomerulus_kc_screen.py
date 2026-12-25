"""Exp. 48: which glomeruli give sparse, odour-specific Kenyon-cell sets? (substrate A, whole brain, no body)
Each glomerulus: up to 38 ORNs (left and right) at 100 Hz for 1 s, seed 1. Readouts: fraction of the 5,177 KCs with
>= 1 spike after 100 ms, KC set per glomerulus (for Jaccard), MBON and PAM fractions.
    PYTHONPATH=src .venv/bin/python experiments/05_learning/48_glomerulus_kc_screen.py > results/exp48.log
"""
import json, numpy as np, pandas as pd
from brian2 import PoissonGroup, Synapses, SpikeMonitor, Network, Hz, ms, seed
from protofly.connectome.network import build_flywire_network
from protofly.neural.lif import DEFAULT_PARAMS
neurons_df = pd.read_csv('data/raw/flywire/neurons.csv.gz'); connections_df = pd.read_csv('data/raw/flywire/connections_princeton.csv.gz')
ann = pd.read_csv('../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv', sep='\t', low_memory=False)
ids = neurons_df.root_id.tolist(); neurons, synapses, index, circuit = build_flywire_network(ids, neurons_df, connections_df)
def idx(mask): return np.array([index[r] for r in ann[mask].root_id if r in index])
kc = idx(ann.cell_class == 'Kenyon_Cell'); pam = idx(ann.cell_type.astype(str).str.startswith('PAM')); mbon = idx(ann.cell_class == 'MBON')
sel = ann[(ann.super_class == 'sensory') & (ann.cell_class == 'olfactory') & ann.side.isin(['left', 'right'])]
GLOMS = ['DM1', 'DM2', 'DM3', 'DM4', 'DM6', 'DL1', 'DL3', 'DL5', 'DA1', 'VA2', 'VM4', 'VA1d']
glom = {g: [index[r] for r in sorted(r for r in sel[sel.cell_type == f'ORN_{g}'].root_id if r in index)[:38]] for g in GLOMS}
pgs, net_objs = {}, []
for g, t in glom.items():
    pg = PoissonGroup(len(t), rates=0 * Hz); sy = Synapses(pg, neurons, model='w : volt', on_pre='v_post += w')
    sy.connect(i=list(range(len(t))), j=t); sy.w = DEFAULT_PARAMS['w_syn'] * 250; pgs[g] = pg; net_objs += [pg, sy]
    for i in t: neurons.rfc[i] = 0 * ms
mon = SpikeMonitor(neurons); net = Network(neurons, synapses, mon, *net_objs); net.store('init')
sets, out = {}, []
for g in GLOMS:
    net.restore('init'); seed(48001)
    for h in GLOMS: pgs[h].rates = (100 if h == g else 0) * Hz
    net.run(1000 * ms); t = np.asarray(mon.t / ms); i = np.asarray(mon.i)[t >= 100]; cnt = np.bincount(i, minlength=len(index))
    sets[g] = sorted(int(k) for k in kc[cnt[kc] > 0])
    out.append(dict(glom=g, orns=len(glom[g]), kc_frac=round(float((cnt[kc] > 0).mean()), 4), mbon_frac=round(float((cnt[mbon] > 0).mean()), 3),
                    pam_frac=round(float((cnt[pam] > 0).mean()), 3))); print(out[-1], flush=True)
J = pd.DataFrame([[len(set(sets[a]) & set(sets[b])) / max(1, len(set(sets[a]) | set(sets[b]))) for b in GLOMS] for a in GLOMS], index=GLOMS, columns=GLOMS)
print(pd.DataFrame(out).to_string()); print('Jaccard of KC sets:'); print(J.round(2).to_string())
json.dump(sets, open('results/exp48_kc_sets.json', 'w'))
