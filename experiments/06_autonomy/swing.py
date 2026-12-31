"""A62. Causal swing-foot placement on the frozen Blend walking replay."""
import sys
from pathlib import Path
import numpy as np
from stance import smooth, trace, SEEDS
from leg_load import Contacts, LEGS

BASE = "docs/phase2-a62-"
MODES = ("blend", "trend", "tilt")


def path(seed, mode):
    return Path(f"results/phase2_a62_wall_{seed}_{mode}.npz")


def classify(up, past):
    if up <= 0 or 1-up*up < .15**2:
        return 0
    return 1 if past-up >= .002 else -1 if up-past >= .002 else 0


def solve(j, direction):
    goal = np.r_[.1*direction, 0.]
    return np.clip(j.T @ np.linalg.solve(j@j.T+.04*np.eye(3), goal), -.08, .08)


def body(v, yaw):
    c, s = np.cos(yaw), np.sin(yaw)
    return [c*v[0]+s*v[1], c*v[1]-s*v[0]]


class Feet:
    def __init__(self, sim, fly, gait):
        import mujoco as mj
        self.mj = mj
        self.model, self.data = sim.mj_model, sim.mj_data
        self.contacts = Contacts(sim, fly)
        self.tip = {}
        for seg, geoms in fly.bodyseg_to_mjcfgeom.items():
            if seg.is_leg() and seg.link == "tarsus5":
                gid = self.model.geom(geoms[0].name).id
                self.tip[LEGS.index(seg.pos)] = self.model.geom_bodyid[gid]
        assert len(self.tip) == 6
        self.indices = [np.flatnonzero(np.array(gait.leg)==leg) for leg in LEGS]
        ids = [self.model.joint(fly.jointdof_to_mjcfjoint[d].name).id for d in gait.order]
        self.dofs = self.model.jnt_dofadr[ids]
        self.jac = np.zeros((3, self.model.nv))

    def correction(self, leg, direction):
        self.mj.mj_jacBody(self.model, self.data, self.jac, None, self.tip[leg])
        return solve(self.jac[:, self.dofs[self.indices[leg]]], direction)

    def points(self):
        points = [[] for _ in LEGS]
        for c in self.data.contact:
            if c.exclude:
                continue
            a, b = int(c.geom1), int(c.geom2)
            if b in self.contacts.ground:
                a, b = b, a
            if a in self.contacts.ground and b in self.contacts.legs:
                points[self.contacts.legs[b]].append(c.pos[:2].copy())
        return points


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
    foot = Feet(sim, fly, gait)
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
    for r in d.iloc[1:].itertuples():
        if r.clear_turn:
            turn = 0.
        origin = applied
        first = gait.tau == 0
        jump = 0.
        for j in range(500):
            if j%10 == 0 and (r.walking or active):
                age = walking % 50 - 30
                if age < 0:
                    age += 50
                # Continue observing first contact during a stop at stance onset.
                if not r.walking:
                    age = ms-next(iter(active.values()))[0]
                if age <= 30:
                    points = foot.points()
                    yaw = _yaw(sim, fly, th)
                    if age == 0:
                        assert not active and not delta.any()
                        w, x, y, z = rotation()
                        lean = np.array([2*(x*z+w*y), 2*(y*z-w*x)])
                        mag = np.linalg.norm(lean)
                        direction = lean/max(mag, 1e-12)
                        label = classify(up[-1], up[-6])
                        eligible = up[-1] > 0 and mag >= .15
                        for leg in ([1, 3, 5] if walking%100 == 30 else [0, 2, 4]):
                            air = not points[leg]
                            act = air and eligible and (mode=="tilt" or (mode=="trend" and label==1))
                            offset = foot.correction(leg, direction) if act else np.zeros(7)
                            delta[foot.indices[leg]] = offset
                            row = [ms, walking, leg, int(air), label, int(act), *body(direction, yaw),
                                   -1, np.nan, np.nan, *offset]
                            events.append(row)
                            if air:
                                active[leg] = row
                    else:
                        for leg, row in list(active.items()):
                            if points[leg]:
                                xy = np.mean(points[leg], axis=0)-position()[:2]
                                row[8:11] = [ms, *body(xy, yaw)]
                                delta[foot.indices[leg]] = 0
                                del active[leg]
                        if age == 30:
                            active.clear()
                    if age == 20:
                        delta.fill(0)
                moving = delta.any()
                if moving:
                    assert 0 <= age < 20
                    for leg, ix in enumerate(foot.indices):
                        if delta[ix].any():
                            assert leg in active and not points[leg]
            turn += (r.target-turn)*dt/.1
            if r.walking:
                u = smooth(min(1., (j+1)/100))
                applied = origin+(turn-origin)*u if j < 100 else turn
                angles, feet = gait.action_step(dt, drive=1., turn=applied)
                if first and j < 100:
                    angles = gait.neutral+u*(angles-gait.neutral)
                if moving:
                    t = age+(j%10+1)/10
                    gain = smooth(min(1., t/5, (20-t)/5))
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
    a = np.array(poses)
    np.testing.assert_allclose(a[:, 1], d.turn, atol=1e-9, rtol=0)
    if mode=="blend":
        with np.load("docs/phase2-a59-body.npz") as f:
            for k, v in [("poses", a), ("up", up[1:])]:
                np.testing.assert_allclose(v, f[f"{seed}_blend_{k}"], atol=1e-7, rtol=0)
    np.savez_compressed(path(seed, mode), poses=a, up=up[1:], control=control, events=events)
    print(seed, mode, "complete", flush=True)


if __name__ == "__main__":
    seed = int(sys.argv[1])
    assert seed in SEEDS
    for mode in MODES:
        if not path(seed, mode).exists():
            simulate(seed, mode)
