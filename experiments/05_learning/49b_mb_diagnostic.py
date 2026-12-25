"""Exp. 49: odour-reward learning in the whole-brain model (substrate A, no body). Plan in docs/learning.md.
CS+ = DM1, CS- = DM4 (exp. 48: lowest KC overlap, Jaccard 0.38). Hand-set elements, stated:
- reward: not simulated through PAM spikes (exp. 47: sugar does not reach PAM in this model); a rewarded trial applies
  the plasticity rule directly, as if the PAM neurons of the target compartments fired;
- rule (after Hige et al. 2015): KC -> MBON weights from KCs active in a rewarded trial are multiplied by (1 - ETA) onto
  MBONs in PAM compartments, defined from the connectome as MBON types receiving >= 100 PAM synapses (13 types).
Protocol: pre-test CS+ and CS- (seeds 1-3, 1 s each); 3 training trials CS+ with reward, 3 CS- without; post-test as
pre. Readouts: spikes of PAM-compartment MBONs, other MBONs, DNa02, DNg100. Pass: PAM-compartment MBON response to CS+
falls by >= 30% and to CS- by < 10%.
    ETA=0.5 PYTHONPATH=src .venv/bin/python experiments/05_learning/49_mb_learning.py > results/exp49.log
"""
import os, json, numpy as np, pandas as pd
from brian2 import PoissonGroup, Synapses, SpikeMonitor, Network, Hz, ms, seed
from protofly.connectome.network import build_flywire_network
from protofly.neural.lif import DEFAULT_PARAMS
ETA = float(os.environ.get('ETA', 0.5)); CSP, CSM = os.environ.get('CSP', 'DM1'), os.environ.get('CSM', 'DM4')
nd = pd.read_csv('data/raw/flywire/neurons.csv.gz'); cd = pd.read_csv('data/raw/flywire/connections_princeton.csv.gz')
ann = pd.read_csv('../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv', sep='\t', low_memory=False)
neurons, synapses, index, circ = build_flywire_network(nd.root_id.tolist(), nd, cd)
cls = ann.set_index('root_id')['cell_class']; typ = ann.set_index('root_id')['cell_type'].astype(str)
def idx(mask): return np.array([index[r] for r in ann[mask].root_id if r in index])
kc = idx(ann.cell_class == 'Kenyon_Cell'); mbon = idx(ann.cell_class == 'MBON')
post_t = circ.post_root_id.map(typ); pre_t = circ.pre_root_id.map(typ)
pam_in = circ[pre_t.str.startswith('PAM') & (circ.post_root_id.map(cls) == 'MBON')].groupby(post_t).syn_count.sum()
PAM_TYPES = sorted(pam_in[pam_in >= 100].index); print('PAM-compartment MBON types', PAM_TYPES)
mb_pam = idx((ann.cell_class == "MBON") & ann.cell_type.astype(str).isin(PAM_TYPES))
mb_other = np.setdiff1d(mbon, mb_pam)
dna02 = idx(ann.cell_type == 'DNa02'); dng100 = idx(ann.cell_type == 'DNg100')
plastic = ((circ.pre_root_id.map(cls) == 'Kenyon_Cell') & post_t.isin(PAM_TYPES)).to_numpy()
pre_idx = circ.pre_index.to_numpy(); print('plastic KC->MBON connections', int(plastic.sum()), 'MBONs', len(mb_pam), 'other', len(mb_other))
sel = ann[(ann.super_class == 'sensory') & (ann.cell_class == 'olfactory') & ann.side.isin(['left', 'right'])]
glom = {g: [index[r] for r in sorted(r for r in sel[sel.cell_type == f'ORN_{g}'].root_id if r in index)[:38]] for g in (CSP, CSM)}
pgs, objs = {}, []
for g, t in glom.items():
    pg = PoissonGroup(len(t), rates=0 * Hz); sy = Synapses(pg, neurons, model='w : volt', on_pre='v_post += w')
    sy.connect(i=list(range(len(t))), j=t); sy.w = DEFAULT_PARAMS['w_syn'] * 250; pgs[g] = pg; objs += [pg, sy]
    for i in t: neurons.rfc[i] = 0 * ms
mon = SpikeMonitor(neurons); net = Network(neurons, synapses, mon, *objs); net.store('init')
def trial(g, sd):
    w = np.asarray(synapses.w_[:]).copy(); net.restore('init'); synapses.w_[:] = w; seed(sd)
    for h in pgs: pgs[h].rates = (100 if h == g else 0) * Hz
    net.run(1000 * ms); t = np.asarray(mon.t / ms); return np.bincount(np.asarray(mon.i)[t >= 100], minlength=len(index))
def read(cnt): return dict(mb_pam=float(cnt[mb_pam].sum()), mb_other=float(cnt[mb_other].sum()), dna02=float(cnt[dna02].sum()),
                           dng100=float(cnt[dng100].sum()), kc=float((cnt[kc] > 0).mean()))
# ---- diagnostics (exp 49 follow-up) ----
w_in = circ[circ.post_root_id.map(cls) == 'MBON']
src = w_in.pre_root_id.map(cls).fillna('none'); tot = w_in.assign(src=src)[post_t[w_in.index].isin(PAM_TYPES)].groupby('src').syn_count.sum().sort_values(ascending=False)
print('input synapses to PAM-compartment MBONs by source class (top 8):'); print((tot / tot.sum()).head(8).round(3).to_string(), flush=True)
sets = {}
for sd in (1, 2, 3):
    c = trial(CSP, 49000 + sd); sets[sd] = set(np.flatnonzero(c[kc] > 0)); print('baseline', sd, read(c), flush=True)
for sd in (100, 101, 102):
    c = trial(CSP, 49000 + sd); sets[sd] = set(np.flatnonzero(c[kc] > 0))
J = lambda a, b: len(a & b) / max(len(a | b), 1)
print('KC Jaccard test vs training seeds:', [round(J(sets[a], sets[b]), 2) for a in (1, 2, 3) for b in (100, 101, 102)], flush=True)
w = np.asarray(synapses.w_[:]).copy(); w[plastic] = 0; synapses.w_[:] = w
for sd in (1, 2, 3): print('KC->PAM-MBON zeroed', sd, read(trial(CSP, 49000 + sd)), flush=True)
print('done')
