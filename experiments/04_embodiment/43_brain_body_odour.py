"""Experiment 43 (docs/embodiment.md): the ProtoFly whole brain driving the NeuroMechFly body.

Loop, every 50 ms: odour at each antenna (funiculus position) -> Poisson rates of the left / right Orco ORNs
(exp(-d / 10 mm) x 100 Hz) -> brain (default substrate A, Brian2) for 50 ms with BPN at 50 Hz -> readout ->
body (flygym 2.1.1, trained gait of exp. 42) for 50 ms.
Hand-set readout, as in experiments 26-34 (not derived from the connectome):
  drive = min(1, DNg100 spikes (L+R) in the window / 8)      (8 = about the no-odour count, exp. 35)
  turn  = clip(0.15 x (DNa02_L - DNa02_R spikes), -1, 1)     (DNa02 predicts ipsiversive steering)
E43_COND: walk (no odour), odour (odour source, intact brain), lesion (odour + the four DNge054 -> DNg100
connections removed, as exp. 34; a diagnostic lesion). 3 s, seed 43. Source at (20, 8) mm, fly at origin facing +x.
E43_INPUT=minnick (exp. 43b): fixed total odour input, only the left-right difference follows the plume, as
Minnick et al. 2026: L, R = 60 (1 +/- a) Hz, a = clip(50 (cL - cR) / (cL + cR), -1, 1) (hand-set gain 50).
E43_CTRL=gate (exp. 43c): the gait walks at full step rate when drive >= 0.25 and stops otherwise (exp. 42b's gait
turns proportionally only at full rate), and turn is clipped to +/-0.6 (its trained range); uses Gait.action_step.
E43_FOOD=r (exp. 46): a food patch of radius r mm at the odour source; while the thorax is on it, the 20 sugar GRNs
of exp. 45 fire at 100 Hz (Poisson, as all inputs). MN9 (L+R) is recorded as the feeding readout.
E43_CTRL=gate_smooth (exp. 46b): as gate, plus hysteresis (start walking when drive >= 0.5, stop only after two
consecutive windows with drive < 0.25) and the turn command low-pass filtered (time constant 100 ms).
E43_GAIT selects the gait file (default exp42_best.npy).
Outputs: results/exp43_{cond}.csv, results/exp43_{cond}.mp4 (tracking camera).
    PYTHONPATH=src .venv-body/bin/python experiments/04_embodiment/43_brain_body_odour.py
"""
import os, csv, math, numpy as np, pandas as pd
from brian2 import PoissonGroup, Synapses, SpikeMonitor, Network, Hz, ms, seed
from flygym.anatomy import BodySegment
from flygym.compose import ActuatorType
from protofly.connectome.known_neurons import (FEEDING_MOTOR_NEURONS, BOLT_PROTOCEREBRAL_NEURONS, FORWARD_LOCOMOTION_DESCENDING_NEURONS,
                                               steering_descending_root_ids, antennal_orco_root_ids)
from protofly.connectome.network import build_flywire_network
from protofly.neural.lif import DEFAULT_PARAMS
from protofly.agents.nmf_gait import build_sim, Gait

COND = os.environ.get('E43_COND', 'walk'); INPUT = os.environ.get('E43_INPUT', 'exp'); TAG = COND + ('' if INPUT == 'exp' else '_' + INPUT) + os.environ.get('E43_TAG', ''); SECONDS = float(os.environ.get('E43_SECONDS', 3.0)); STEP = 0.05
SOURCE = np.array([float(v) for v in os.environ.get('E43_SRC', '20,8').split(',')]); L_MM, MAX_HZ = 10.0, 100.0
DNGE054 = [720575940622161366, 720575940620541099]

neurons_df = pd.read_csv('data/raw/flywire/neurons.csv.gz')
connections_df = pd.read_csv('data/raw/flywire/connections_princeton.csv.gz')
ann = pd.read_csv('../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv', sep='\t', low_memory=False)
ids = neurons_df.root_id.tolist()
neurons, synapses, index, circuit = build_flywire_network(ids, neurons_df, connections_df)
dng = FORWARD_LOCOMOTION_DESCENDING_NEURONS['DNg100']; i_dng = [index[dng['left']], index[dng['right']]]
if COND == 'lesion':
    rows = (circuit.pre_root_id.isin(DNGE054) & circuit.post_root_id.isin([dng['left'], dng['right']])).to_numpy()
    w = np.asarray(synapses.w_[:]); w[rows] = 0; synapses.w_[:] = w; print('lesioned connections:', int(rows.sum()))
st = steering_descending_root_ids(); i_l, i_r = index[st['DNa02_L']], index[st['DNa02_R']]
orco = antennal_orco_root_ids(ann, substrate_root_ids=ids)
bpn = [index[r] for d in BOLT_PROTOCEREBRAL_NEURONS.values() for s in ('left', 'right') for r in d[s] if r in index]
def drive(targets):
    pg = PoissonGroup(len(targets), rates=0 * Hz)
    sy = Synapses(pg, neurons, model='w : volt', on_pre='v_post += w'); sy.connect(i=list(range(len(targets))), j=targets)
    sy.w = DEFAULT_PARAMS['w_syn'] * 250
    for i in targets: neurons.rfc[i] = 0 * ms
    return pg, sy
lpg, lsy = drive([index[r] for r in orco['left']]); rpg, rsy = drive([index[r] for r in orco['right']])
bpg, bsy = drive(bpn); bpg.rates = 50 * Hz
FOOD = float(os.environ.get('E43_FOOD', 0))
TURN_GAIN = float(os.environ.get('E43_TURNGAIN', 0.15))  # exp. 46d: 0.4
_src = open('experiments/00_connectome_validation/32_unlabelled_nt_diagnostic.py').read(); _a = _src.index('SUGAR_REFERENCE = [')
SUGAR = eval(_src[_a + len('SUGAR_REFERENCE = '):_src.index(']', _a) + 1])
spg, ssy = drive([index[r] for r in SUGAR if r in index]); i_mn9 = [index[FEEDING_MOTOR_NEURONS['MN9'][s]] for s in ('left', 'right')]
mon = SpikeMonitor(neurons, record=False)  # counts only
net = Network(neurons, synapses, lpg, lsy, rpg, rsy, bpg, bsy, spg, ssy, mon); seed(int(os.environ.get('E43_SEED', 43)))

sim, fly, pose = build_sim(camera=True)
renderer = sim.set_renderer([fly._protofly_cam], camera_res=(240, 320), playback_speed=0.25)
gait = Gait(fly, pose, np.load(os.environ.get('E43_GAIT', 'results/exp42_best.npy'))); sim.reset(); sim.warmup()
segs = fly.get_bodysegs_order(); th = segs.index(BodySegment('c_thorax'))
ant = {s: segs.index(BodySegment(f'{s}_funiculus')) for s in 'lr'}
rows_out, t_gait, prev = [], 0.0, mon.count[:].copy()
walking, low_run, turn_f = True, 0, 0.0
CTRL = os.environ.get('E43_CTRL', '')
for k in range(int(SECONDS / STEP)):
    pos = sim.get_body_positions(fly.name)
    conc = {s: math.exp(-np.linalg.norm(pos[ant[s]][:2] - SOURCE) / L_MM) for s in 'lr'}
    if INPUT == 'minnick':
        a = float(np.clip(50 * (conc['l'] - conc['r']) / (conc['l'] + conc['r']), -1, 1))
        lh, rh = 60 * (1 + a), 60 * (1 - a)
    else:
        lh, rh = conc['l'] * MAX_HZ, conc['r'] * MAX_HZ
    if COND == 'walk': lh = rh = 0.0
    lpg.rates = lh * Hz; rpg.rates = rh * Hz
    th_xy = pos[th][:2]; on_food = FOOD > 0 and np.linalg.norm(th_xy - SOURCE) <= FOOD
    spg.rates = (100 if on_food else 0) * Hz
    net.run(STEP * 1000 * ms)
    c = mon.count[:]; d = c - prev; prev = c.copy()
    n_dng, n_l, n_r = int(d[i_dng].sum()), int(d[i_l]), int(d[i_r]); n_mn9 = int(d[i_mn9].sum())
    drv, turn = min(1.0, n_dng / 8), float(np.clip(TURN_GAIN * (n_l - n_r), -1, 1))
    if CTRL == 'gate_smooth':
        low_run = low_run + 1 if drv < 0.25 else 0
        if walking and low_run >= 2: walking = False
        elif not walking and drv >= 0.5: walking = True
    for _ in range(int(STEP / sim.timestep)):
        if CTRL == 'gate_smooth':
            TM = float(os.environ.get('E43_TURNMAX', 0.6))  # exp. 46c: 1.0 with the exp. 42c gait
            turn_f += (float(np.clip(turn, -TM, TM)) - turn_f) * sim.timestep / 0.1
            a, adh = gait.action_step(sim.timestep, drive=1.0 if walking else 0.0, turn=turn_f)
        elif CTRL == 'gate':
            a, adh = gait.action_step(sim.timestep, drive=1.0 if drv >= 0.25 else 0.0, turn=float(np.clip(turn, -0.6, 0.6)))
        else:
            a, adh = gait.action(t_gait, drive=drv, turn=turn); t_gait += sim.timestep
        sim.set_actuator_inputs(fly.name, ActuatorType.POSITION, a); sim.set_leg_adhesion_states(fly.name, adh)
        sim.step(); sim.render_as_needed()
    p = sim.get_body_positions(fly.name)[th]; qw, qx, qy, qz = sim.get_body_rotations(fly.name)[th]
    rows_out.append(dict(up=1 - 2 * (qx * qx + qy * qy), walking=int(walking) if CTRL == 'gate_smooth' else -1, t=round((k + 1) * STEP, 2), x=p[0], y=p[1], z=p[2], conc_l=conc['l'], conc_r=conc['r'],
                         dng100=n_dng, mn9=n_mn9, on_food=int(on_food), dna02_l=n_l, dna02_r=n_r, drive=drv, turn=turn,
                         dist=float(np.linalg.norm(p[:2] - SOURCE))))
    print(rows_out[-1] if k % 10 == 0 else '', end='\n' if k % 10 == 0 else '', flush=True)
pd.DataFrame(rows_out).to_csv(f'results/exp43_{TAG}.csv', index=False)
renderer.save_video(f'results/exp43_{TAG}.mp4')
df = pd.DataFrame(rows_out)
print(f'{TAG}: path {np.hypot(np.diff(df.x), np.diff(df.y)).sum():.2f} mm, start->end distance to source '
      f'{np.linalg.norm(SOURCE):.2f} -> {df.dist.iloc[-1]:.2f} mm, mean DNg100/window {df.dng100.mean():.1f}, '
      f'mean drive {df.drive.mean():.2f}')
