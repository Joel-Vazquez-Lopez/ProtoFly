"""Experiment 35 (docs/phase0_closeout.md): why is DNge054 driven so strongly, and does odour input cause it?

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
CONDS = {'bpn': (50, 0), 'bpn_orn25': (50, 25), 'bpn_orn50': (50, 50), 'bpn_orn100': (50, 100), 'orn100': (0, 100)}
SEEDS = [1, 2, 3, 4, 5]

neurons_df = pd.read_csv('data/raw/flywire/neurons.csv.gz')
connections_df = pd.read_csv('data/raw/flywire/connections_princeton.csv.gz')
ann = pd.read_csv('../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv', sep='\t', low_memory=False)
ids = neurons_df['root_id'].tolist()
orco = antennal_orco_root_ids(ann, substrate_root_ids=ids); orn_ids = list(orco['left']) + list(orco['right'])
import os
NT_MAP = {'acetylcholine': 'ACH', 'gaba': 'GABA', 'glutamate': 'GLUT', 'dopamine': 'DA', 'serotonin': 'SER', 'octopamine': 'OCT'}
COND_NT = os.environ.get('E35_NT', 'A')  # A default; C: unlabelled neurons take Schlegel top_nt
neurons, synapses, index, circuit = build_flywire_network(ids, neurons_df, connections_df,
    nt_fill_series=ann.set_index('root_id')['top_nt'].map(NT_MAP) if COND_NT == 'C' else None)
ctype = ann.set_index('root_id')['cell_type']

# ---- structure (no simulation)
print('=== DNge054 inputs by synapse count (default signs) ===')
for side, r in DNGE054.items():
    rows = circuit[circuit.post_root_id == r].copy(); rows['type'] = rows.pre_root_id.map(ctype)
    pos, neg = rows[rows.sign > 0].syn_count.sum(), rows[rows.sign < 0].syn_count.sum()
    print(f'DNge054_{side}: {len(rows)} inputs; excitatory synapses {pos}, inhibitory {neg}, silent {rows[rows.sign == 0].syn_count.sum()}')
    top = rows[rows.sign > 0].groupby('type', dropna=False).syn_count.sum().sort_values(ascending=False).head(8)
    print('  top excitatory input types:', ', '.join(f'{t}={n}' for t, n in top.items()))
exc = circuit[circuit.sign > 0]; nxt = collections.defaultdict(list)
for a, b in zip(exc.pre_root_id.to_numpy(), exc.post_root_id.to_numpy()): nxt[a].append(b)
def hops(src, dst):
    seen, frontier, d = set(src), list(src), 0
    while frontier and d < 8:
        if dst & set(frontier): return d
        d += 1; nf = []
        for a in frontier:
            for b in nxt.get(a, ()):
                if b not in seen: seen.add(b); nf.append(b)
        frontier = nf
    return None
for name, src in (('Orco ORNs', orn_ids), ('BPN', BPN)):
    print(f'shortest excitatory path {name} -> DNge054: {hops(src, set(DNGE054.values()))} synapses; -> DNg100: {hops(src, set(DNG100.values()))}')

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
        if cond == 'bpn_orn100' and sd == 1:
            counts = mon.count[:]
            inp = circuit[circuit.post_root_id.isin(DNGE054.values()) & (circuit.sign > 0)].copy()
            inp['spikes'] = counts[inp.pre_index.to_numpy()]; inp['drive'] = inp.spikes * inp.syn_count
            inp['type'] = inp.pre_root_id.map(ctype)
            src_act = inp.groupby('type', dropna=False).agg(drive=('drive', 'sum'), spikes=('spikes', 'sum')).sort_values('drive', ascending=False).head(10)
df = pd.DataFrame(rows); df.to_csv(f'results/exp35_{COND_NT}_trials.csv', index=False)
print('\n=== mean over seeds ===')
print(df.drop(columns='seed').groupby('condition', sort=False).mean().round(1).to_string())
print('\n=== DNge054 most active excitatory input types in bpn_orn100 (seed 1; drive = spikes x synapses) ===')
print(src_act.to_string())
