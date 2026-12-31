"""A65. Add selective or broad vertical reach to A64 original."""
import sys
import numpy as np
from pathlib import Path
from support import Gauge, body, LEGS, SEEDS, smooth, trace

BASE = "docs/phase2-a65-"
MODES = ("original", "selective", "broad")


def down(j):
    goal = np.array([0., 0., -.15])
    return np.clip(j.T @ np.linalg.solve(j@j.T+.04*np.eye(3), goal), -.10, .10)


class Reach(Gauge):
    def __init__(self, sim, fly, gait):
        super().__init__(sim, fly, gait)
        self.plane, = self.contacts.ground
        self.ids = [sorted(g for g in self.tarsi if self.contacts.legs[g]==l) for l in range(6)]
        assert all(len(group)==5 for group in self.ids)

    def distances(self):
        distance = self.mj.mj_geomDistance
        return [min(distance(self.model, self.data, self.plane, g, 100., None)
                    for g in group) for group in self.ids]

    def vertical(self, leg):
        self.mj.mj_jacBody(self.model, self.data, self.jac, None, self.tip[leg])
        return down(self.jac[:, self.dofs[self.indices[leg]]])


def path(seed, mode):
    return Path(f"results/phase2_a65_{seed}_{mode}.npz")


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
    streak = np.zeros(6, int)
    active = {}
    extending = {}
    requests = []
    clearance = np.zeros_like(gains)
    vertical_gain = np.zeros_like(gains)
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
        clearance[ms] = foot.distances()
        row = sensor[ms]
        foot.read(ms, row, feet, yaw, position())
        good = (row[:, 1]>0) & (row[:, 2]-40*row[:, 3] >= .1*weight)
        streak[:] = (streak+1)*good
        return yaw, row[:, 0]>0

    w, x, y, z = rotation()
    up.append(1-2*(x*x+y*y))
    sample()
    for r in d.iloc[1:].itertuples():
        if r.clear_turn:
            turn = 0.
        origin = applied
        first = gait.tau == 0
        jump = 0.
        for j in range(500):
            if j%10 == 0:
                yaw, ground = sense()
                for leg, e in list(active.items()):
                    age = walking-e[1]
                    if ground[leg] or age>=30:
                        del active[leg]
                for leg, e in list(extending.items()):
                    if e[3]<0 and (streak[leg]>=3 or walking-e[1]>=50):
                        e[3:6] = [ms, walking, vertical_gain[ms, leg]]
                    if e[3]>=0 and walking-e[4]>=5:
                        del extending[leg]
                if r.walking and walking%50==30 and up[-1]>0:
                    if mode=="broad" or (mode=="selective" and up[-1]<.95):
                        for leg in ([1, 3, 5] if walking%100==30 else [0, 2, 4]):
                            if ground[leg]:
                                continue
                            assert leg not in extending
                            e = [ms, walking, leg, -1, -1, 0., *foot.vertical(leg)]
                            extending[leg] = e
                            requests.append(e)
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
                    vertical = [(leg, foot.indices[leg], np.array(e[6:]), walking-e[1], e[4], e[5])
                                for leg, e in extending.items()]
                    for leg, e in active.items():
                        schedule.append((leg, foot.indices[leg], np.array(e[6:]), walking-e[1], e[4], e[5]))
                else:
                    gains[ms+1] = gains[ms]
                    vertical_gain[ms+1] = vertical_gain[ms]
            turn += (r.target-turn)*dt/.1
            if r.walking:
                u = smooth(min(1., (j+1)/100))
                applied = origin+(turn-origin)*u if j<100 else turn
                angles, feet = gait.action_step(dt, drive=1., turn=applied)
                if first and j<100:
                    angles = gait.neutral+u*(angles-gait.neutral)
                for leg, ix, offset, age, release, initial in schedule:
                    step = (j%10+1)/10
                    t = age+step
                    gain = smooth(min(1., t/5, (30-t)/5))
                    angles[ix] += gain*offset
                    if j%10==9:
                        gains[ms+1, leg] = gain
                for leg, ix, offset, age, release, initial in vertical:
                    step = (j%10+1)/10
                    if release>=0:
                        gain = initial*smooth(1-(walking-release+step)/5)
                    else:
                        gain = smooth(min(1., (age+step)/5))
                    angles[ix] += gain*offset
                    if j%10==9:
                        vertical_gain[ms+1, leg] = gain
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
        sample()
        control.append([gait.tau, applied, jump, int(r.walking), 0, 0])
    sense()
    if mode=="original":
        with np.load("docs/phase2-a64-original.npz") as f:
            for k, v in [("poses", poses), ("up", up[1:])]:
                np.testing.assert_allclose(v, f[f"{seed}_original_{k}"], atol=1e-7, rtol=0)
    np.savez_compressed(path(seed, mode), poses=poses, up=up[1:], control=control, events=events,
                        lean=lean, sensor=sensor, weight=weight, gains=gains,
                        clearance=clearance, vertical_gain=vertical_gain,
                        requests=np.asarray(requests).reshape(-1, 13))
    print(seed, mode, "complete", flush=True)


if __name__=="__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in MODES:
        if not path(seed, mode).exists():
            simulate(seed, mode)
