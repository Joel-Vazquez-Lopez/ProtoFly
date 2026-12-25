"""Experiment 45 (docs/embodiment.md): does sugar taste stop the walking command and start feeding?

Brain only, BPN 50 Hz, 1 s, 5 seeds. Sugar = the 21 sugar GRNs of experiment 32 / Shiu et al.; odour = both Orco
ORN populations at 60 Hz (the 'equal' input of exp. 44). E45_BRAIN = lesion (DNge054 -> DNg100 removed, the brain
that walks in odour) or intact. Conditions: bpn, bpn_sugar (sugar 100 Hz), bpn_odour, bpn_odour_sugar.
Readout (100-1000 ms): DNg100 L+R, MN9 L+R (feeding motor neuron), DNa02 L, R.
Rule, written before running: sugar stops walking if DNg100 drops by >= 50% relative to the same condition without
sugar; sugar starts feeding if MN9 (L+R) >= 20 spikes/s.
"""
import os, numpy as np, pandas as pd
from brian2 import PoissonGroup, Synapses, SpikeMonitor, Network, Hz, ms, seed
from protofly.connectome.known_neurons import (BOLT_PROTOCEREBRAL_NEURONS, FORWARD_LOCOMOTION_DESCENDING_NEURONS,
                                               steering_descending_root_ids, antennal_orco_root_ids, FEEDING_MOTOR_NEURONS)
from protofly.connectome.network import build_flywire_network
from protofly.neural.lif import DEFAULT_PARAMS
src = open('experiments/00_connectome_validation/32_unlabelled_nt_diagnostic.py').read()
SUGAR = eval(src[src.index('SUGAR_REFERENCE = [') + len('SUGAR_REFERENCE = '):src.index(']', src.index('SUGAR_REFERENCE = [')) + 1])
BRAIN = os.environ.get('E45_BRAIN', 'lesion'); DNGE054 = [720575940622161366, 720575940620541099]
neurons_df = pd.read_csv('data/raw/flywire/neurons.csv.gz'); connections_df = pd.read_csv('data/raw/flywire/connections_princeton.csv.gz')
ann = pd.read_csv('../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv', sep='\t', low_memory=False)
ids = neurons_df.root_id.tolist(); neurons, synapses, index, circuit = build_flywire_network(ids, neurons_df, connections_df)
dng = FORWARD_LOCOMOTION_DESCENDING_NEURONS['DNg100']
if BRAIN == 'lesion':
    rows = (circuit.pre_root_id.isin(DNGE054) & circuit.post_root_id.isin([dng['left'], dng['right']])).to_numpy()
    w = np.asarray(synapses.w_[:]); w[rows] = 0; synapses.w_[:] = w; print('lesioned', int(rows.sum()))
st = steering_descending_root_ids(); i_l, i_r = index[st['DNa02_L']], index[st['DNa02_R']]
i_d = [index[dng['left']], index[dng['right']]]; i_mn9 = [index[FEEDING_MOTOR_NEURONS["MN9"][s]] for s in ('left', 'right')]
orco = antennal_orco_root_ids(ann, substrate_root_ids=ids)
bpn = [index[r] for d in BOLT_PROTOCEREBRAL_NEURONS.values() for s in ('left', 'right') for r in d[s] if r in index]
sugar = [index[r] for r in SUGAR if r in index]; print('sugar GRNs', len(sugar))
def drive(t):
    pg = PoissonGroup(len(t), rates=0 * Hz); sy = Synapses(pg, neurons, model='w : volt', on_pre='v_post += w')
    sy.connect(i=list(range(len(t))), j=t); sy.w = DEFAULT_PARAMS['w_syn'] * 250
    for i in t: neurons.rfc[i] = 0 * ms
    return pg, sy
opg, osy = drive([index[r] for r in orco['left'] + orco['right']]); spg, ssy = drive(sugar); bpg, bsy = drive(bpn)
mon = SpikeMonitor(neurons); net = Network(neurons, synapses, opg, osy, spg, ssy, bpg, bsy, mon); net.store('init')
out = []
for cond, (od, su) in {'bpn': (0, 0), 'bpn_sugar': (0, 100), 'bpn_odour': (60, 0), 'bpn_odour_sugar': (60, 100)}.items():
    for sd in range(1, 6):
        net.restore('init'); seed(45000 + sd); bpg.rates = 50 * Hz; opg.rates = od * Hz; spg.rates = su * Hz
        net.run(1000 * ms); t = np.asarray(mon.t / ms); i = np.asarray(mon.i); late = t >= 100
        out.append(dict(cond=cond, seed=sd, dng100=int((np.isin(i, i_d) & late).sum()), mn9=int((np.isin(i, i_mn9) & late).sum()),
                        dna02_l=int(((i == i_l) & late).sum()), dna02_r=int(((i == i_r) & late).sum())))
        print(out[-1], flush=True)
df = pd.DataFrame(out); df.to_csv(f'results/exp45_{BRAIN}_trials.csv', index=False)
print(df.drop(columns='seed').groupby('cond', sort=False).mean().round(1).to_string())
