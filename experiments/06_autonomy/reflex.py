"""A60. Instrumented mechanical replays with causal amplitude regulation."""
import sys
from pathlib import Path
import numpy as np
from noisy_body import trace, SEEDS

BASE = "docs/phase2-a60-"
MODES = ("blend","feedback","fixed")
DECAY = np.exp(-.0001/.010)


def response(up,count,omega):
    risk = min(1.,max(0.,(.95-up)/.12,(3-count)/3,(omega-10)/20))
    return 1-.45*risk


def path(seed,mode):
    return Path(f"results/phase2_a60_{seed}_{mode}.npz")


def smooth(u):
    return u*u*(3-2*u)


def simulate(seed,mode):
    from flygym.anatomy import BodySegment
    from flygym.compose import ActuatorType
    from protofly.agents.nmf_gait import build_sim,Gait,_yaw
    assert mode in (*MODES,"ramp")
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
    sensor = []
    def observe(feet,scale):
        found,force,*_ = sim.get_ground_contact_info(fly.name)
        q = sim.get_body_rotations(fly.name)[th]
        z = sim.get_body_positions(fly.name)[th,2]
        omega = 0. if not sensor else 2*np.arccos(min(1.,abs(np.dot(q,sensor[-1][:4]))))/.001
        sensor.append([*q,z,omega,scale,*(found>0),*np.linalg.norm(force,axis=1),*feet])
        return response(orientation(),np.count_nonzero(found>0),omega)
    scale = 1.
    if mode=="fixed":
        with np.load(path(seed,"feedback")) as f:
            scale = float(f["mean_scale"])
    desired = observe(all_feet,scale)
    total = 0.
    nwalk = 0
    for r in d.iloc[1:].itertuples():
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
            turn += (r.target-turn)*dt/.1
            if r.walking:
                u = smooth(min(1.,(j+1)/100))
                applied = origin+(turn-origin)*u if j<100 else turn
                drive = (j+.5)/100 if starting and j<100 else 1.
                angles,feet = gait.action_step(dt,drive=drive,turn=applied)
                if first and j<100:
                    angles = gait.neutral+u*(angles-gait.neutral)
                if mode=="feedback":
                    scale = desired+(scale-desired)*DECAY
                if mode in ("feedback","fixed"):
                    angles = gait.neutral+scale*(angles-gait.neutral)
                total += scale
                nwalk += 1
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
                desired = observe(feet,scale)
        sample()
        control.append([gait.tau,applied,jump,int(r.walking),int(starting),int(braking)])
        previous = r.walking
    a = np.array(poses)
    np.testing.assert_allclose(a[:,1],d.turn,atol=1e-9,rtol=0)
    if mode in ("blend","ramp"):
        with np.load("docs/phase2-a59-body.npz") as f:
            np.testing.assert_allclose(a,f[f"{seed}_{mode}_poses"],rtol=0,atol=1e-7)
            np.testing.assert_allclose(up,f[f"{seed}_{mode}_up"],rtol=0,atol=1e-7)
    assert np.isfinite(sensor).all()
    np.savez_compressed(path(seed,mode),poses=a,up=up,control=control,sensor=sensor,
                        mean_scale=total/nwalk,legs=[str(x) for x in fly.get_legs_order()])
    print(seed,mode,"complete",flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in (*MODES,"ramp") if seed in (657011,657014) else MODES:
        if not path(seed,mode).exists():
            simulate(seed,mode)
