"""Experiment 47 (docs/learning.md): are the ingredients of odour-sugar learning present in the model?

Brain only, default substrate, no BPN, 1 s, 3 seeds, readouts 100-1000 ms. Conditions: none; DM1 (38 ORNs at
100 Hz, as exp. 37); DA2 (38 ORNs at 100 Hz); sugar (20 GRNs at 100 Hz, as exp. 45); DM1 + sugar.
Readouts: fraction of Kenyon cells (5,177) with >= 1 spike; Jaccard overlap of the DM1 and DA2 KC sets (seed 1);
PAM DANs active and their mean rate; MBONs active and their mean rate.
Criteria for 'ready to add plasticity', written before running: KC coding sparse (< 20% active per odour) and
odour-specific (Jaccard < 0.5), and sugar activates PAM DANs (>= 10% of PAM active).
"""
import numpy as np, pandas as pd
from brian2 import PoissonGroup, Synapses, SpikeMonitor, Network, Hz, ms, seed
from protofly.connectome.network import build_flywire_network
from protofly.neural.lif import DEFAULT_PARAMS
neurons_df = pd.read_csv('data/raw/flywire/neurons.csv.gz'); connections_df = pd.read_csv('data/raw/flywire/connections_princeton.csv.gz')
ann = pd.read_csv('../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv', sep='\t', low_memory=False)
import os
NT = os.environ.get('E47_NT', 'A'); NT_MAP = {'acetylcholine': 'ACH', 'gaba': 'GABA', 'glutamate': 'GLUT', 'dopamine': 'DA', 'serotonin': 'SER', 'octopamine': 'OCT'}
ids = neurons_df.root_id.tolist(); neurons, synapses, index, circuit = build_flywire_network(ids, neurons_df, connections_df,
    nt_fill_series=ann.set_index('root_id')['top_nt'].map(NT_MAP) if NT == 'C' else None)
SCALE = float(os.environ.get('E47_ALLN', 1.0))
if SCALE != 1.0:  # exp. 47b: Minnick et al.'s matched variant, cholinergic ALLN -> ALPN weights x SCALE (as exp. 41)
    cls = ann.set_index('root_id')['cell_class']
    rows = ((circuit.pre_root_id.map(cls) == 'ALLN') & (circuit.nt_type == 'ACH') & (circuit.post_root_id.map(cls) == 'ALPN')).to_numpy()
    w = np.asarray(synapses.w_[:]); w[rows] *= SCALE; synapses.w_[:] = w; print('scaled ALLN->ALPN', int(rows.sum()), SCALE)
def idx(mask): return np.array([index[r] for r in ann[mask].root_id if r in index])
kc = idx(ann.cell_class == 'Kenyon_Cell'); pam = idx(ann.cell_type.astype(str).str.startswith('PAM')); mbon = idx(ann.cell_class == 'MBON')
sel = ann[(ann.super_class == 'sensory') & (ann.cell_class == 'olfactory') & ann.side.isin(['left', 'right'])]
glom = {g: [index[r] for r in sorted(r for r in sel[sel.cell_type == f'ORN_{g}'].root_id if r in index)[:38]] for g in ('DM1', 'DA2')}
_s = open('experiments/00_connectome_validation/32_unlabelled_nt_diagnostic.py').read(); _a = _s.index('SUGAR_REFERENCE = [')
sugar = [index[r] for r in eval(_s[_a + len('SUGAR_REFERENCE = '):_s.index(']', _a) + 1]) if r in index]
print(f'KC {len(kc)}, PAM {len(pam)}, MBON {len(mbon)}, sugar GRNs {len(sugar)}')
def drive(t):
    pg = PoissonGroup(len(t), rates=0 * Hz); sy = Synapses(pg, neurons, model='w : volt', on_pre='v_post += w')
    sy.connect(i=list(range(len(t))), j=t); sy.w = DEFAULT_PARAMS['w_syn'] * 250
    for i in t: neurons.rfc[i] = 0 * ms
    return pg, sy
g1, s1 = drive(glom['DM1']); g2, s2 = drive(glom['DA2']); g3, s3 = drive(sugar)
mon = SpikeMonitor(neurons); net = Network(neurons, synapses, g1, s1, g2, s2, g3, s3, mon); net.store('init')
CONDS = {'none': (0, 0, 0), 'DM1': (100, 0, 0), 'DA2': (0, 100, 0), 'sugar': (0, 0, 100), 'DM1_sugar': (100, 0, 100)}
out, sets = [], {}
for cond, (a, b, c) in CONDS.items():
    for sd in (1, 2, 3):
        net.restore('init'); seed(47000 + sd); g1.rates = a * Hz; g2.rates = b * Hz; g3.rates = c * Hz
        net.run(1000 * ms); t = np.asarray(mon.t / ms); i = np.asarray(mon.i)[t >= 100]
        cnt = np.bincount(i, minlength=len(index))
        if sd == 1: sets[cond] = set(kc[cnt[kc] > 0])
        out.append(dict(cond=cond, seed=sd, kc_frac=(cnt[kc] > 0).mean(), pam_frac=(cnt[pam] > 0).mean(),
                        pam_rate=cnt[pam].mean() / 0.9, mbon_frac=(cnt[mbon] > 0).mean(), mbon_rate=cnt[mbon].mean() / 0.9))
        print(out[-1], flush=True)
df = pd.DataFrame(out); df.to_csv(f'results/exp47_{NT}_{SCALE}_trials.csv', index=False)
print(df.drop(columns='seed').groupby('cond', sort=False).mean().round(3).to_string())
A, B = sets['DM1'], sets['DA2']; print('KC Jaccard DM1 vs DA2 (seed 1):', round(len(A & B) / max(1, len(A | B)), 3), len(A), len(B))
