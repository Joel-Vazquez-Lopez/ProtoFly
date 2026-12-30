"""Mechanics-only controls with a frozen neural command stream."""
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from withdrawal_report import read

NAMES = ["withdraw","repeat"]
MODES = {"original":1,"mirror":-1,"straight":0}
POSE = ["x","y","z","yaw","up"]


def simulate(name,trace=None,modes=MODES,reset_step=None,bypass_step=None):
    from flygym.anatomy import BodySegment
    from flygym.compose import ActuatorType
    from protofly.agents.nmf_gait import build_sim, Gait, _yaw

    d = read(name) if trace is None else trace
    for mode,factor in modes.items():
        sim,fly,pose = build_sim()
        th = fly.get_bodysegs_order().index(BodySegment("c_thorax"))
        gait = Gait(fly,pose,np.load("results/exp42c_best.npy"))
        sim.reset()
        sim.warmup()
        start = sim.time
        dt = sim.timestep
        steps = round(.05/dt)
        turn = 0.
        rows = []
        for r in d.itertuples():
            if r.step:
                if r.step==reset_step or getattr(r,"clear_turn",False):
                    turn = 0.
                tau = getattr(r,"turn_tau",.1)
                for _ in range(steps):
                    if bypass_step is not None and r.step>=bypass_step:
                        turn = factor*r.target
                    else:
                        turn += (factor*r.target-turn)*dt/tau
                    if not r.walking and gait.tau==0:
                        angles,feet = gait.neutral,np.ones(6)
                    else:
                        angles,feet = gait.action_step(dt,drive=float(r.walking),turn=turn)
                    sim.set_actuator_inputs(fly.name,ActuatorType.POSITION,angles)
                    sim.set_leg_adhesion_states(fly.name,feet)
                    sim.step()
            xyz = sim.get_body_positions(fly.name)[th]
            _,qx,qy,_ = sim.get_body_rotations(fly.name)[th]
            rows.append([sim.time-start,turn,*xyz,_yaw(sim,fly,th),1-2*(qx*qx+qy*qy)])
            if r.step%400==0:
                print(name,mode,r.step,flush=True)
        a = pd.DataFrame(rows,columns=["body_s","turn",*POSE])
        np.testing.assert_allclose(a.turn,factor*d.turn,rtol=0,atol=1e-8)
        if mode=="original":
            np.testing.assert_allclose(a[POSE],d[POSE],rtol=0,atol=1e-7)
        a.to_csv(f"results/phase2_{name}_{mode}.csv",index=False)


def audit(traces):
    rows = []
    for name in NAMES:
        d = read(name)
        post = d.iloc[101:]
        for mode,factor in MODES.items():
            a = traces[name+"_"+mode]
            assert a.shape==(1201,7) and np.isfinite(a).all()
            np.testing.assert_allclose(a[:,0],d.brain_s,atol=1e-7,rtol=0)
            np.testing.assert_allclose(a[:,1],factor*d.turn,atol=1e-8,rtol=0)
            if mode=="original":
                np.testing.assert_allclose(a[:,2:],d[POSE],atol=1e-7,rtol=0)
            yaw = np.unwrap(a[:,5])
            xy = a[:,2:4]
            turns = (yaw[-1]-yaw[0])/(2*np.pi)
            if mode=="original":
                original = turns
            passes = (mode=="original" or (mode=="mirror" and turns*original<0 and abs(turns)>=.5*abs(original))
                      or (mode=="straight" and abs(turns)<=.25*abs(original)))
            rows.append([name,mode,post.dna_l.sum(),post.dna_r.sum(),turns,
                         np.linalg.norm(np.diff(xy,axis=0),axis=1).sum(),np.linalg.norm(xy[-1]-xy[0]),
                         a[:,6].min(),passes and a[:,6].min()>=.8])
    return pd.DataFrame(rows,columns="history mode post_left post_right turns path_mm distance_mm min_up passed".split())


if __name__=="__main__":
    arg = sys.argv[1]
    if arg in NAMES:
        simulate(arg)
    elif arg=="score":
        data = {n+"_"+m:pd.read_csv(f"results/phase2_{n}_{m}.csv",float_precision="round_trip").to_numpy()
                for n in NAMES for m in MODES}
        s = audit(data)
        print(s.to_string(index=False))
        s.to_csv("docs/phase2-a03-summary.csv",index=False)
        np.savez_compressed("docs/phase2-a03.npz",**data)
