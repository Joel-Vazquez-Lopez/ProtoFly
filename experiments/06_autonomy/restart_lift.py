"""A66. Kinematic trace and two early restart interventions."""
import sys
from pathlib import Path
import numpy as np
from reach import Reach, body, LEGS, SEEDS, smooth, trace

BASE = "docs/phase2-a66-"
MODES = ("original", "half", "ease")


def path(seed, mode):
    return Path(f"results/phase2_a66_{seed}_{mode}.npz")


def simulate(seed, mode):
    from flygym.anatomy import BodySegment
    from flygym.compose import ActuatorType
    from protofly.agents.nmf_gait import build_sim, Gait, _yaw
    d = trace(seed, "a56")
    sim, fly, pose = build_sim()
    th = fly.get_bodysegs_order().index(BodySegment("c_thorax"))
    gait = Gait(fly, pose, np.load("results/exp42c_best.npy"))
    sim.reset()
    sim.warmup()
    dt = sim.timestep
    assert np.isclose(dt, .0001) and gait.freq == 10 and gait.duty == .6
    foot = Reach(sim, fly, gait)
    weight = -foot.model.body_mass.sum()*foot.model.opt.gravity[2]
    assert weight > 0
    start = sim.time
    turn = applied = 0.
    last = gait.neutral.copy()
    poses, up, control, events = [], [], [], []
    sensor = np.zeros((12001, 6, 6))
    gains = np.zeros((12001, 6))
    lean = np.zeros((12001, 2))
    gaps = np.zeros_like(gains)
    kin, actual, commands, checkpoints = [], [], [], []
    adr = foot.model.jnt_qposadr[foot.model.dof_jntid[foot.dofs]]
    tips = [foot.tip[i] for i in range(6)]
    assert len(adr)==42 and len(set(adr))==42
    prev = False
    active = {}
    feet = np.zeros(6)
    ms = walking = 0

    def position():
        return sim.get_body_positions(fly.name)[th]

    def rotation():
        return sim.get_body_rotations(fly.name)[th]

    def sample():
        poses.append([sim.time-start, turn, *position(), _yaw(sim, fly, th), up[-1]])

    def sense():
        w, x, y, z = rotation()
        yaw = _yaw(sim, fly, th)
        lean[ms] = body([2*(x*z+w*y), 2*(y*z-w*x)], yaw)
        row = sensor[ms]
        foot.read(ms, row, feet, yaw, position())
        gaps[ms] = foot.distances()
        if 1250<=ms<=1650:
            kin.append([ms, *position(), w, x, y, z, *foot.data.xpos[tips].ravel()])
            actual.append(foot.data.qpos[adr].copy())
            commands.append(last.copy())
        return yaw, row[:, 0]>0

    w, x, y, z = rotation()
    up.append(1-2*(x*x+y*y))
    sample()
    for r in d.iloc[1:].itertuples():
        if r.clear_turn:
            turn = 0.
        origin = applied
        first = gait.tau == 0
        restart = bool(r.walking and not prev and not first)
        frozen = last.copy()
        jump = 0.
        for j in range(500):
            if j%10 == 0:
                yaw, ground = sense()
                for leg, e in list(active.items()):
                    age = walking-e[1]
                    if ground[leg] or age>=30:
                        del active[leg]
                if r.walking and walking%50==20 and up[-1]>0:
                    mag = np.linalg.norm(lean[ms])
                    if mag>=.15:
                        direction = np.array(body(lean[ms]/mag, -yaw))
                        for leg in ([1, 3, 5] if walking%100==20 else [0, 2, 4]):
                            if ground[leg]:
                                continue
                            assert leg not in active
                            offset = foot.correction(leg, direction)
                            e = [ms, walking, leg, -1, -1, 0., *offset]
                            active[leg] = e
                            events.append(e)
                if r.walking:
                    schedule = []
                    for leg, e in active.items():
                        schedule.append((leg, foot.indices[leg], np.array(e[6:]), walking-e[1]))
                else:
                    gains[ms+1] = gains[ms]
            turn += (r.target-turn)*dt/.1
            if r.walking:
                u = smooth(min(1., (j+1)/100))
                applied = origin+(turn-origin)*u if j<100 else turn
                angles, feet = gait.action_step(dt, drive=1., turn=applied)
                if first and j<100:
                    angles = gait.neutral+u*(angles-gait.neutral)
                lift_delta = np.zeros_like(angles) if restart and j%10==9 else None
                if restart and (mode=="half" or j%10==9):
                    st, progress = gait._stance_frac(2*np.pi*gait.freq*gait.tau+gait.offset)
                    lift_delta = .5*gait.lift*np.where(st, 0., np.sin(np.pi*progress))
                for leg, ix, offset, age in schedule:
                    step = (j%10+1)/10
                    t = age+step
                    gain = smooth(min(1., t/5, (30-t)/5))
                    angles[ix] += gain*offset
                    if j%10==9:
                        gains[ms+1, leg] = gain
                if restart:
                    if j%10==9:
                        raw = angles.copy()
                    if mode=="half":
                        angles -= lift_delta
                    elif mode=="ease" and j<300:
                        angles = frozen+smooth((j+1)/300)*(angles-frozen)
                    if j%10==9:
                        checkpoints.append([ms+1, *frozen, *raw, *lift_delta, *angles])
                jump = max(jump, np.max(np.abs(angles-last)))
            else:
                angles, feet = last, np.ones(6)
            last = angles
            sim.set_actuator_inputs(fly.name, ActuatorType.POSITION, angles)
            sim.set_leg_adhesion_states(fly.name, feet)
            sim.step()
            if j%10==9:
                _, x, y, _ = rotation()
                up.append(1-2*(x*x+y*y))
                ms += 1
                walking += int(r.walking)
        prev = r.walking
        sample()
        control.append([gait.tau, applied, jump, int(r.walking), 0, 0])
    sense()
    if mode=="original":
        with np.load("docs/phase2-a65-original.npz") as f:
            for k, v in [("poses", poses), ("up", up[1:]), ("clearance", gaps)]:
                np.testing.assert_allclose(v, f[f"{seed}_original_{k}"], atol=1e-7, rtol=0)
    np.savez_compressed(path(seed, mode), poses=poses, up=up[1:], control=control, events=events,
                        lean=lean, sensor=sensor, weight=weight, gains=gains,
                        clearance=gaps, kin=kin, actual=actual, commands=commands,
                        order=[d.name for d in gait.order], lift=gait.lift, phase=gait.offset,
                        checkpoints=np.asarray(checkpoints).reshape(-1, 169))
    print(seed, mode, "complete", flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in MODES:
        if not path(seed, mode).exists():
            simulate(seed, mode)
