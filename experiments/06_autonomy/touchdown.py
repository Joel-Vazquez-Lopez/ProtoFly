"""A63. Leg-specific online prediction of lean at first subsequent contact."""
from pathlib import Path
import sys
import numpy as np
from swing import Feet, LEGS, body, SEEDS, trace, smooth

BASE = "docs/phase2-a63-"
MODES = ("blend", "forecast", "present")


def path(seed, mode):
    return Path(f"results/phase2_a63_{seed}_{mode}.npz")


def feature(now, past):
    return np.r_[1., now, 5*(now-past)]


class Predictor:
    def __init__(self):
        self.gram = np.eye(5)
        self.rhs = np.zeros((5, 2))
        self.n = 0

    def predict(self, x):
        change = x @ np.linalg.solve(self.gram, self.rhs)
        return x[1:3]+change/max(1., np.linalg.norm(change)/.30)

    def update(self, x, landing):
        self.gram += np.outer(x, x)
        self.rhs += np.outer(x, landing-x[1:3])
        self.n += 1


class Recorder(Feet):
    def __init__(self, sim, fly, gait):
        super().__init__(sim, fly, gait)
        self.tarsi = {self.model.geom(g.name).id for seg, gs in fly.bodyseg_to_mjcfgeom.items()
                      if seg.is_leg() and seg.link.startswith("tarsus") for g in gs}
        assert {self.contacts.legs[g] for g in self.tarsi} == set(range(6))

    def sense(self, row):
        for c in self.data.contact:
            if c.exclude:
                continue
            a, b = int(c.geom1), int(c.geom2)
            if b in self.contacts.ground:
                a, b = b, a
            if a in self.contacts.ground and b in self.contacts.legs:
                v = row[self.contacts.legs[b]]
                v[0] += 1
                v[1] += b in self.tarsi
                v[2:] += c.pos[:2]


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
    foot = Recorder(sim, fly, gait)
    models = [Predictor() for _ in LEGS]
    sensor = np.zeros((12001, 6, 4))
    lean = np.zeros((12001, 2))
    waiting = {}
    touches = []
    last_ground = np.ones(6, bool)
    start = sim.time
    turn = applied = 0.
    last = gait.neutral.copy()
    poses, up, control, events = [], [], [], []
    active = {}
    delta = np.zeros_like(last)
    ms = walking = 0

    def position():
        return sim.get_body_positions(fly.name)[th]

    def sample():
        poses.append([sim.time-start, turn, *position(), _yaw(sim, fly, th), up[-1]])

    def rotation():
        return sim.get_body_rotations(fly.name)[th]

    w, x, y, z = rotation()
    up.append(1-2*(x*x+y*y))
    sample()
    def sense():
        nonlocal last_ground
        w, x, y, z = rotation()
        yaw = _yaw(sim, fly, th)
        lean[ms] = body([2*(x*z+w*y), 2*(y*z-w*x)], yaw)
        row = sensor[ms]
        foot.sense(row)
        grounded = row[:, 0] > 0
        for leg in np.flatnonzero(grounded & ~last_ground):
            offset = row[leg, 2:]/row[leg, 0]-position()[:2]
            touches.append([ms, leg, *body(offset, yaw)])
        last_ground = grounded
        for leg, (time, feat) in list(waiting.items()):
            if grounded[leg]:
                models[leg].update(feat, lean[ms])
            if grounded[leg] or ms-time == 90:
                del waiting[leg]
        for leg in list(active):
            if grounded[leg] or walking%50 == 0:
                delta[foot.indices[leg]] = 0
                del active[leg]
        return yaw, grounded

    for r in d.iloc[1:].itertuples():
        if r.clear_turn:
            turn = 0.
        origin = applied
        first = gait.tau == 0
        jump = 0.
        for j in range(500):
            if j%10 == 0:
                yaw, grounded = sense()
                age = walking%50-20
                if r.walking and age == 0:
                    assert not active and not delta.any()
                    feat = feature(lean[ms], lean[ms-5])
                    for leg in ([1, 3, 5] if walking%100 == 20 else [0, 2, 4]):
                        if grounded[leg]:
                            continue
                        assert leg not in waiting
                        pred = models[leg].predict(feat)
                        waiting[leg] = (ms, feat)
                        target = pred if mode=="forecast" else lean[ms]
                        mag = np.linalg.norm(target)
                        act = mode!="blend" and up[-1] > 0 and mag >= .15
                        offset = np.zeros(7)
                        if act:
                            direction = np.array(body(target/mag, -yaw))
                            offset = foot.correction(leg, direction)
                            delta[foot.indices[leg]] = offset
                            active[leg] = True
                        events.append([ms, walking, leg, models[leg].n, *pred, int(act), *offset])
                if active:
                    assert r.walking and 0 <= age < 30 and not grounded[list(active)].any()
            turn += (r.target-turn)*dt/.1
            if r.walking:
                u = smooth(min(1., (j+1)/100))
                applied = origin+(turn-origin)*u if j < 100 else turn
                angles, feet = gait.action_step(dt, drive=1., turn=applied)
                if first and j < 100:
                    angles = gait.neutral+u*(angles-gait.neutral)
                if active:
                    t = age+(j%10+1)/10
                    gain = smooth(min(1., t/5, (30-t)/5))
                    if gain > 0:
                        assert not np.any(feet[[i for i in active]])
                        angles += gain*delta
                jump = max(jump, np.max(np.abs(angles-last)))
            else:
                assert not delta.any()
                angles, feet = last, np.ones(6)
            last = angles
            sim.set_actuator_inputs(fly.name, ActuatorType.POSITION, angles)
            sim.set_leg_adhesion_states(fly.name, feet)
            sim.step()
            if j%10 == 9:
                _, x, y, _ = rotation()
                up.append(1-2*(x*x+y*y))
                ms += 1
                walking += int(r.walking)
                if walking%50 == 0:
                    delta.fill(0)
        sample()
        control.append([gait.tau, applied, jump, int(r.walking), 0, 0])
    sense()
    a = np.array(poses)
    np.testing.assert_allclose(a[:, 1], d.turn, atol=1e-9, rtol=0)
    if mode=="blend":
        with np.load("docs/phase2-a59-body.npz") as f:
            for k, v in [("poses", a), ("up", up[1:])]:
                np.testing.assert_allclose(v, f[f"{seed}_blend_{k}"], atol=1e-7, rtol=0)
    np.savez_compressed(path(seed, mode), poses=a, up=up[1:], control=control, events=events,
                        lean=lean, contacts=sensor[:, :, :2].astype(int), touches=touches)
    print(seed, mode, "complete", flush=True)


if __name__ == "__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in MODES:
        if not path(seed, mode).exists():
            simulate(seed, mode)
