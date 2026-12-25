"""Experiment 44 (docs/embodiment.md): does a left/right odour difference reach the steering neurons DNa02?

Brain only, BPN 50 Hz, lesion of the four DNge054 -> DNg100 connections (as exp. 34/43), 1 s, 5 seeds.
Conditions (left ORN Hz, right ORN Hz): none (0, 0), equal (60, 60), left (100, 20), right (20, 100).
Readout: DNa02 L and R spikes (100-1000 ms) and DNg100 (L+R). Ipsiversive steering predicts left > right in 'left'.
"""
import numpy as np, pandas as pd
from brian2 import PoissonGroup, Synapses, SpikeMonitor, Network, Hz, ms, seed
from protofly.connectome.known_neurons import (BOLT_PROTOCEREBRAL_NEURONS, FORWARD_LOCOMOTION_DESCENDING_NEURONS,
                                               steering_descending_root_ids, antennal_orco_root_ids)
from protofly.connectome.network import build_flywire_network
from protofly.neural.lif import DEFAULT_PARAMS
DNGE054 = [720575940622161366, 720575940620541099]
neurons_df = pd.read_csv('data/raw/flywire/neurons.csv.gz'); connections_df = pd.read_csv('data/raw/flywire/connections_princeton.csv.gz')
ann = pd.read_csv('../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv', sep='\t', low_memory=False)
ids = neurons_df.root_id.tolist(); neurons, synapses, index, circuit = build_flywire_network(ids, neurons_df, connections_df)
dng = FORWARD_LOCOMOTION_DESCENDING_NEURONS['DNg100']
rows = (circuit.pre_root_id.isin(DNGE054) & circuit.post_root_id.isin([dng['left'], dng['right']])).to_numpy()
w = np.asarray(synapses.w_[:]); w[rows] = 0; synapses.w_[:] = w
st = steering_descending_root_ids(); i_l, i_r = index[st['DNa02_L']], index[st['DNa02_R']]; i_d = [index[dng['left']], index[dng['right']]]
orco = antennal_orco_root_ids(ann, substrate_root_ids=ids)
bpn = [index[r] for d in BOLT_PROTOCEREBRAL_NEURONS.values() for s in ('left', 'right') for r in d[s] if r in index]
def drive(t):
    pg = PoissonGroup(len(t), rates=0 * Hz); sy = Synapses(pg, neurons, model='w : volt', on_pre='v_post += w')
    sy.connect(i=list(range(len(t))), j=t); sy.w = DEFAULT_PARAMS['w_syn'] * 250
    for i in t: neurons.rfc[i] = 0 * ms
    return pg, sy
lpg, lsy = drive([index[r] for r in orco['left']]); rpg, rsy = drive([index[r] for r in orco['right']]); bpg, bsy = drive(bpn)
mon = SpikeMonitor(neurons); net = Network(neurons, synapses, lpg, lsy, rpg, rsy, bpg, bsy, mon); net.store('init')
out = []
for cond, (lh, rh) in {'none': (0, 0), 'equal': (60, 60), 'left': (100, 20), 'right': (20, 100)}.items():
    for sd in range(1, 6):
        net.restore('init'); seed(44000 + sd); bpg.rates = 50 * Hz; lpg.rates = lh * Hz; rpg.rates = rh * Hz
        net.run(1000 * ms); t = np.asarray(mon.t / ms); i = np.asarray(mon.i); late = t >= 100
        out.append(dict(cond=cond, seed=sd, dna02_l=int(((i == i_l) & late).sum()), dna02_r=int(((i == i_r) & late).sum()),
                        dng100=int((np.isin(i, i_d) & late).sum())))
        print(out[-1], flush=True)
df = pd.DataFrame(out); df.to_csv('results/exp44_trials.csv', index=False)
df['l_minus_r'] = df.dna02_l - df.dna02_r
print(df.drop(columns='seed').groupby('cond', sort=False).mean().round(1).to_string())
