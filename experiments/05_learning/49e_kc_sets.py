"""Exp. 49e: which KCs carry the CS- fall? Depress all CS+ KCs (A), CS+-only KCs (B), a random size-matched control (C). KCSCALE hand-set. Plan in docs/learning.md.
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
KCSCALE = float(os.environ.get('KCSCALE', 3))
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
w = np.asarray(synapses.w_[:]).copy(); w[plastic] *= KCSCALE; synapses.w_[:] = w
mon = SpikeMonitor(neurons); net = Network(neurons, synapses, mon, *objs); net.store('init')
def trial(g, sd):
    w = np.asarray(synapses.w_[:]).copy(); net.restore('init'); synapses.w_[:] = w; seed(sd)
    for h in pgs: pgs[h].rates = (100 if h == g else 0) * Hz
    net.run(1000 * ms); t = np.asarray(mon.t / ms); return np.bincount(np.asarray(mon.i)[t >= 100], minlength=len(index))
def read(cnt): return dict(mb_pam=float(cnt[mb_pam].sum()), mb_other=float(cnt[mb_other].sum()), dna02=float(cnt[dna02].sum()),
                           dng100=float(cnt[dng100].sum()), kc=float((cnt[kc] > 0).mean()))
J = lambda a, b: len(a & b) / max(len(a | b), 1)
cnts = {g: [trial(g, 49000 + sd) for sd in (1, 2, 3)] for g in (CSP, CSM)}
pre = {g: float(np.mean([read(c)['mb_pam'] for c in cnts[g]])) for g in (CSP, CSM)}
kcset = {g: set(np.flatnonzero(sum((c > 0).astype(int) for c in cnts[g]) >= 2)) & set(kc.tolist()) for g in (CSP, CSM)}
print('pre MBON spikes', pre, 'KC set sizes', {g: len(v) for g, v in kcset.items()}, 'Jaccard', round(J(kcset[CSP], kcset[CSM]), 2), flush=True)
only = kcset[CSP] - kcset[CSM]
rng = np.random.default_rng(49)
pool = np.array(sorted(set(kc.tolist()) - kcset[CSP] - kcset[CSM])); ctrl = set(rng.choice(pool, size=len(only), replace=False).tolist())
sets = {'A all CS+ KCs': kcset[CSP], 'B CS+-only KCs': only, 'C random control': ctrl}
w0 = np.asarray(synapses.w_[:]).copy(); res = {}
for name, ks in sets.items():
    mask = np.zeros(len(index), bool); mask[list(ks)] = True
    w = w0.copy(); m = plastic & mask[pre_idx]; w[m] *= 0.5; synapses.w_[:] = w
    post = {g: float(np.mean([read(trial(g, 49000 + sd))['mb_pam'] for sd in (1, 2, 3)])) for g in (CSP, CSM)}
    res[name] = {g: 100 * (post[g] - pre[g]) / max(pre[g], 1) for g in post}
    print(f'{name}: KCs {len(ks)}, depressed connections {int(m.sum())}, CS+ {pre[CSP]:.0f} -> {post[CSP]:.0f} ({res[name][CSP]:+.0f}%), CS- {pre[CSM]:.0f} -> {post[CSM]:.0f} ({res[name][CSM]:+.0f}%)', flush=True)
synapses.w_[:] = w0; print('done')
