"""Experiment 39 (docs/phase0_closeout.md): low odour rates (2, 5, 10 Hz to all Orco ORNs) with BPN 50 Hz, no
adaptation (E38_SCOPE=olf E38_DA=0 reproduces the default model exactly). Derived from experiment 38.
Derived from experiment 35 (same inputs, seeds, readouts). Adaptation: on each spike a += d_a, a decays with
tau_a = 200 ms and is subtracted from the membrane drive. E38_SCOPE = all | olf (ORNs, AL projection and local
neurons only); E38_DA = increment in mV. Default substrate (A).

(Experiment 35 header follows.)

One brain (default substrate, condition A), no body. 1 s per trial, 5 seeds per condition. Inputs exactly as
experiments 26/33 (Poisson, weight 250 x w_syn, refractory 0 for stimulated neurons):
  bpn          BPN at 50 Hz only (the walking-promoting input), no odour
  bpn_orn25    BPN + all Orco ORNs (both sides) at 25 Hz
  bpn_orn50    BPN + Orco ORNs at 50 Hz
  bpn_orn100   BPN + Orco ORNs at 100 Hz (the maximum used in experiments 26/33)
  orn100       Orco ORNs at 100 Hz, no BPN
Readouts: DNg100 and DNge054 spike counts (left, right), 0-100 ms and 100-1000 ms; for DNge054, its most active
excitatory inputs in bpn_orn100. Also, without simulation: DNge054's strongest inputs by synapse count, and the
shortest excitatory path length from Orco ORNs and from BPN to DNge054.
    PYTHONPATH=src .venv/bin/python experiments/03_five_fly_population/35_dnge054_drive.py
"""
import collections, json
import numpy as np
import pandas as pd
from brian2 import PoissonGroup, Synapses, SpikeMonitor, Network, Hz, ms, seed

from protofly.connectome.known_neurons import (BOLT_PROTOCEREBRAL_NEURONS, FORWARD_LOCOMOTION_DESCENDING_NEURONS,
                                               antennal_orco_root_ids)
from protofly.connectome.network import build_flywire_network
from protofly.neural.lif import DEFAULT_PARAMS

DNGE054 = {'R': 720575940622161366, 'L': 720575940620541099}
DNG100 = {'L': FORWARD_LOCOMOTION_DESCENDING_NEURONS['DNg100']['left'], 'R': FORWARD_LOCOMOTION_DESCENDING_NEURONS['DNg100']['right']}
BPN = [r for d in BOLT_PROTOCEREBRAL_NEURONS.values() for s in ('left', 'right') for r in d[s]]
CONDS = {'bpn_orn2': (50, 2), 'bpn_orn5': (50, 5), 'bpn_orn10': (50, 10)}
SEEDS = [1, 2, 3, 4, 5]

neurons_df = pd.read_csv('data/raw/flywire/neurons.csv.gz')
connections_df = pd.read_csv('data/raw/flywire/connections_princeton.csv.gz')
ann = pd.read_csv('../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv', sep='\t', low_memory=False)
ids = neurons_df['root_id'].tolist()
orco = antennal_orco_root_ids(ann, substrate_root_ids=ids); orn_ids = list(orco['left']) + list(orco['right'])
import os
from brian2 import mV
SCOPE, DA = os.environ['E38_SCOPE'], float(os.environ['E38_DA'])
neurons, synapses, index, circuit = build_flywire_network(ids, neurons_df, connections_df, adaptation_tau=200 * ms)
if SCOPE == 'all': targets = list(range(len(index)))
else:
    olf = ann[ann.cell_class.isin(['olfactory', 'ALPN', 'ALLN'])].root_id
    targets = [index[r] for r in olf if r in index]
neurons.d_a[targets] = DA * mV
print(f'adaptation: scope {SCOPE}, d_a {DA} mV, tau_a 200 ms, neurons {len(targets)}')
ctype = ann.set_index('root_id')['cell_type']

# ---- simulation
orn_idx = [index[r] for r in orn_ids]; bpn_idx = [index[r] for r in BPN if r in index]
def drive(targets):
    pg = PoissonGroup(len(targets), rates=0 * Hz)
    sy = Synapses(pg, neurons, model='w : volt', on_pre='v_post += w'); sy.connect(i=list(range(len(targets))), j=targets)
    sy.w = DEFAULT_PARAMS['w_syn'] * 250
    for i in targets: neurons.rfc[i] = 0 * ms
    return pg, sy
orn_pg, orn_sy = drive(orn_idx); bpn_pg, bpn_sy = drive(bpn_idx)
mon = SpikeMonitor(neurons)
net = Network(neurons, synapses, orn_pg, orn_sy, bpn_pg, bpn_sy, mon); net.store('initial')
watch = {f'DNg100_{s}': index[r] for s, r in DNG100.items()} | {f'DNge054_{s}': index[r] for s, r in DNGE054.items()}
rows, src_act = [], None
for cond, (bpn_hz, orn_hz) in CONDS.items():
    for sd in SEEDS:
        net.restore('initial'); seed(35000 + sd)
        bpn_pg.rates = bpn_hz * Hz; orn_pg.rates = orn_hz * Hz
        net.run(1000 * ms)
        t = np.asarray(mon.t / ms); i = np.asarray(mon.i)
        rec = {'condition': cond, 'seed': sd, 'active_neurons': int((mon.count[:] > 0).sum())}
        for k, ix in watch.items():
            tt = t[i == ix]; rec[f'{k}_early'] = int((tt < 100).sum()); rec[f'{k}_late'] = int((tt >= 100).sum())
        rows.append(rec); print(rec, flush=True)
        if False:
            counts = mon.count[:]
            inp = circuit[circuit.post_root_id.isin(DNGE054.values()) & (circuit.sign > 0)].copy()
            inp['spikes'] = counts[inp.pre_index.to_numpy()]; inp['drive'] = inp.spikes * inp.syn_count
            inp['type'] = inp.pre_root_id.map(ctype)
            src_act = inp.groupby('type', dropna=False).agg(drive=('drive', 'sum'), spikes=('spikes', 'sum')).sort_values('drive', ascending=False).head(10)
df = pd.DataFrame(rows); df.to_csv(f'results/exp39_trials.csv', index=False)
print('\n=== mean over seeds ===')
print(df.drop(columns='seed').groupby('condition', sort=False).mean().round(1).to_string())
