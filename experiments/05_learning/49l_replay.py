"""49l. Frozen 49j setup. Run PYTHONPATH=src python experiments/05_learning/49l_replay.py."""
from pathlib import Path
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


if __name__ == "__main__":
    old = np.load("results/exp49j.npz")
    roots = np.array(sorted(index))
    np.testing.assert_array_equal(roots, old["roots"])
    np.testing.assert_array_equal(mb_pam, old["sources"])
    assert len(old["selected"]) == 113
    baseline = np.asarray(synapses.w_[:]).copy()
    deletion = baseline.copy()
    deletion[plastic & np.isin(pre_idx, old["selected"])] = 0
    conditions = (baseline, deletion)
    for k, weights in enumerate(conditions):
        synapses.w_[:] = weights
        np.testing.assert_array_equal(trial(CSP, 49004), old["counts"][k, 0, 0])
    print("Both whole-brain checks passed", flush=True)

    side = ann.set_index("root_id").side.reindex(roots).to_numpy()
    motor = np.concatenate([group[np.argsort(side[group])] for group in (dna02, dng100)])
    assert list(side[motor]) == ["left", "right"] * 2
    for sd in range(49103, 49115):
        path = Path(f"results/exp49l_{sd}.npz")
        if path.exists():
            continue
        counts = np.zeros((2, 2, len(index)), dtype=np.int32)
        windows = np.zeros((2, 2, 4, 18), dtype=np.int32)
        for o, odour in enumerate((CSP, CSM)):
            for k, weights in enumerate(conditions):
                synapses.w_[:] = weights
                counts[k, o] = trial(odour, sd)
                times = np.asarray(mon.t / ms)
                cells = np.asarray(mon.i)
                for j, i in enumerate(motor):
                    windows[k, o, j] = np.histogram(times[cells == i], np.arange(100, 1001, 50))[0]
                np.testing.assert_array_equal(windows[k, o].sum(axis=1), counts[k, o, motor])
        temp = path.with_suffix(".tmp.npz")
        np.savez_compressed(temp, counts=counts, windows=windows, motor=motor, seed=sd, kc=kc)
        temp.replace(path)
        print(sd, counts[:, :, mb_pam].sum(axis=-1).tolist(),
              windows.sum(axis=-1).tolist(), flush=True)
