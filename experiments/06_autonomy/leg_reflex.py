"""A61. Selective joint excursion control on the frozen A59 gait."""
import sys
import numpy as np
import pandas as pd
from pathlib import Path
from noisy_body import trace, SEEDS
from stance import smooth
from leg_load import Contacts, LEGS

BASE = "docs/phase2-a61-"
MODES = ("local","uniform")
DECAY = np.exp(-.0001/.010)


def path(seed,mode):
    return Path(f"results/phase2_a61_{seed}_{mode}.npz")


def simulate(seed,mode):
    from flygym.anatomy import BodySegment
    from flygym.compose import ActuatorType
    from protofly.agents.nmf_gait import build_sim,Gait,_yaw
    assert mode in (*MODES,"blend","ramp")
    d = trace(seed,"a56")
    sim,fly,pose = build_sim()
    th = fly.get_bodysegs_order().index(BodySegment("c_thorax"))
    gait = Gait(fly,pose,np.load("results/exp42c_best.npy"))
    sim.reset()
    sim.warmup()
    dt = sim.timestep
    assert np.isclose(dt,.0001) and gait.freq==10 and gait.duty==.6
    start = sim.time
    turn = applied = 0.
    previous = False
    last = gait.neutral.copy()
    all_feet = np.ones(6)
    poses,up,control = [],[],[]
    def orientation():
        _,x,y,_ = sim.get_body_rotations(fly.name)[th]
        return 1-2*(x*x+y*y)
    def sample():
        poses.append([sim.time-start,turn,*sim.get_body_positions(fly.name)[th],
                      _yaw(sim,fly,th),orientation()])
    sample()
    diagnosis = mode in ("blend","ramp")
    ends = pd.read_csv("docs/phase2-a60-falls.csv").unstable_ms.to_numpy()
    ticks = {k for end in ends for k in range(end-50,end)}
    contacts = Contacts(sim,fly)
    joint = np.array([LEGS.index(v) for v in gait.leg])
    assert len(set(joint))==6
    scale = np.ones(6)
    if mode=="uniform":
        with np.load(path(seed,"local")) as f:
            uniform = f["targets"].mean(axis=1)
    targets,records,scales = [],[],[]
    ms = 0
    for r in d.iloc[1:83 if diagnosis else None].itertuples():
        if r.clear_turn:
            turn = 0.
        origin = applied
        first = gait.tau==0
        if mode=="ramp" and first and r.walking:
            gait.tau = .005  # initialize the phase at mid-overlap on the first start only
        jump = 0.
        braking = mode=="ramp" and previous and not r.walking
        starting = mode=="ramp" and not previous and r.walking
        for j in range(500):
            if j%10==0:
                if mode=="uniform":
                    desired = np.full(6,uniform[ms])
                elif not diagnosis or ms in ticks:
                    q = sim.get_body_rotations(fly.name)[th]
                    desired,record = contacts.read(ms,q,save=diagnosis)
                    records.append(record)
                if not diagnosis:
                    targets.append(desired)
                ms += 1
            turn += (r.target-turn)*dt/.1
            if r.walking:
                u = smooth(min(1.,(j+1)/100))
                applied = origin+(turn-origin)*u if j<100 else turn
                drive = (j+.5)/100 if starting and j<100 else 1.
                angles,feet = gait.action_step(dt,drive=drive,turn=applied)
                if first and j<100:
                    angles = gait.neutral+u*(angles-gait.neutral)
                if not diagnosis:
                    scale = desired+(scale-desired)*DECAY
                    angles = gait.neutral+scale[joint]*(angles-gait.neutral)
            elif braking and j<100:
                angles,_ = gait.action_step(dt,drive=1-(j+.5)/100,turn=applied)
                feet = all_feet
                assert (gait.tau+.00000001)%.05 < .010001
            else:
                angles,feet = last,all_feet
            if angles is not last:
                jump = max(jump,np.max(np.abs(angles-last)))
            last = angles
            sim.set_actuator_inputs(fly.name,ActuatorType.POSITION,angles)
            sim.set_leg_adhesion_states(fly.name,feet)
            sim.step()
            if j%10==9:
                up.append(orientation())
                scales.append(scale)
        sample()
        control.append([gait.tau,applied,jump,int(r.walking),int(starting),int(braking)])
        previous = r.walking
    a = np.array(poses)
    np.testing.assert_allclose(a[:,1],d.turn.iloc[:len(a)],atol=1e-9,rtol=0)
    if diagnosis:
        with np.load("docs/phase2-a59-body.npz") as f:
            np.testing.assert_allclose(a,f[f"{seed}_{mode}_poses"][:83],rtol=0,atol=1e-7)
            np.testing.assert_allclose(up,f[f"{seed}_{mode}_up"][:4100],rtol=0,atol=1e-7)
        np.savez_compressed(path(seed,mode),poses=a,up=up,points=contacts.rows,samples=contacts.samples)
    else:
        np.savez_compressed(path(seed,mode),poses=a,up=up,control=control,targets=targets,records=records,scales=scales)
    print(seed,mode,"complete",flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in (["blend","ramp"] if seed in (657011,657014) else ["blend"])+list(MODES):
        if not path(seed,mode).exists():
            simulate(seed,mode)
