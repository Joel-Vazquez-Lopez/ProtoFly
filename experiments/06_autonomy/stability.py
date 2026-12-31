"""A58. Prefix-matched mechanics and body-only restarts on archived commands."""
from pathlib import Path
import sys
import numpy as np
from noisy_body import trace
from noisy import SEEDS,schedule

FALL = 657014
BASE = "docs/phase2-a58-"
DETAIL = "time x y z qw qx qy qz up walking turn phase joint_delta adhesive".split()


def jobs():
    with np.load("docs/phase2-a57-body.npz") as f:
        stop = int(np.flatnonzero(f[f"{FALL}_a56"][:,6]<.8)[0])
    d,old = [trace(FALL,k) for k in ("a56","a55")]
    diff = np.flatnonzero(d.walking.to_numpy()[:stop+1]!=old.walking.to_numpy()[:stop+1])
    assert d.walking.iloc[diff].all()
    yield "a56",d,0
    yield "a55",old,0
    for name,ids in [(f"omit{i}",[i]) for i in diff]+[("omit_all",diff)]:
        v = d.copy()
        v.loc[ids,"walking"] = False
        yield name,v,min(ids)-1
    k = max(0,stop-5)
    for mode in ("no_reset","zero","hold","continuous"):
        v = d.copy()
        if mode=="no_reset":
            v.loc[k+1:,"clear_turn"] = False
        elif mode=="zero":
            v.loc[k+1:,"target"] = 0.
            v.loc[k+1:,"clear_turn"] = False
        elif mode=="continuous":
            v.loc[k+1:,"walking"] = True
        yield mode,v,k


def selected(seed):
    rev = schedule(seed)[1:-2]
    return rev[:3]+rev[-3:]


def simulate(d,start,end,mode,change=0):
    from flygym.anatomy import BodySegment
    from flygym.compose import ActuatorType
    from protofly.agents.nmf_gait import build_sim,Gait,_yaw
    sim,fly,pose = build_sim()
    th = fly.get_bodysegs_order().index(BodySegment("c_thorax"))
    gait = Gait(fly,pose,np.load("results/exp42c_best.npy"))
    sim.reset()
    sim.warmup()
    dt = sim.timestep
    assert np.isclose(dt,.0001)
    t0 = sim.time
    turn = float(d.turn.iloc[start])
    last = gait.neutral.copy()
    samples,detail = [],[]
    def sample():
        xyz = sim.get_body_positions(fly.name)[th]
        _,qx,qy,_ = sim.get_body_rotations(fly.name)[th]
        samples.append([sim.time-t0,turn,*xyz,_yaw(sim,fly,th),1-2*(qx*qx+qy*qy)])
    sample()
    for r in d.iloc[start+1:end+1].itertuples():
        if r.clear_turn:
            turn = 0.
        detailed = mode in ("a56","a55") and r.step<=40
        jump = 0.
        for j in range(500):
            turn += (r.target-turn)*dt/.1
            if mode=="hold" and r.step>change and not r.walking:
                angles,feet = last,np.ones(6)
            elif not r.walking and gait.tau==0:
                angles,feet = gait.neutral,np.ones(6)
            else:
                angles,feet = gait.action_step(dt,drive=float(r.walking),turn=turn)
            if detailed:
                jump = max(jump,np.max(np.abs(angles-last)))
            last = angles
            sim.set_actuator_inputs(fly.name,ActuatorType.POSITION,angles)
            sim.set_leg_adhesion_states(fly.name,feet)
            sim.step()
            if detailed and j%10==9:
                xyz = sim.get_body_positions(fly.name)[th]
                q = sim.get_body_rotations(fly.name)[th]
                detail.append([sim.time-t0,*xyz,*q,1-2*(q[1]**2+q[2]**2),int(r.walking),
                               turn,(10*gait.tau)%1,jump,feet.sum()])
                jump = 0.
        sample()
    return np.array(samples),np.array(detail)


def path(name):
    return Path(f"results/phase2_a58_{name}.npz")


def main(worker):
    for name,d,k in list(jobs())[worker::2]:
        if not path(name).exists():
            a,b = simulate(d,0,240,name,k)
            np.savez_compressed(path(name),poses=a,detail=b)
            print(name,a[:,6].min(),flush=True)
    for seed in list(SEEDS)[worker::2]:
        if not path(seed).exists():
            d = trace(seed,"a56")
            data = {str(i):simulate(d,i,j,"fresh")[0] for i,j,*_ in selected(seed)}
            np.savez_compressed(path(seed),**data)
            print(seed,len(data),flush=True)


if __name__=="__main__":
    main(int(sys.argv[1]))
