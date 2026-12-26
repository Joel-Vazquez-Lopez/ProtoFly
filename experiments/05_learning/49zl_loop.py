"""49zl. Quantised sensory feedback with continuous NeuroMechFly mechanics."""
import argparse
import csv
from itertools import product

import numpy as np


def sources(side):
    theta = np.deg2rad(55)*(1-2*side)
    return 22*np.array([np.cos(theta), np.sin(theta)])


def sense(pose, goal):
    x, y, angle, _ = pose
    dx, dy = goal-[x, y]
    return int(np.hypot(dx, dy) <= 14), int(dy*np.cos(angle)-dx*np.sin(angle) < 0)


class Physics:
    def __init__(self):
        from flygym.anatomy import BodySegment
        from flygym.compose import ActuatorType
        from protofly.agents.nmf_gait import build_sim, Gait, _yaw
        self.sim, self.fly, self.pose = build_sim()
        self.th = self.fly.get_bodysegs_order().index(BodySegment("c_thorax"))
        self.mode, self.gait_type, self.yaw = ActuatorType.POSITION, Gait, _yaw
        self.params = np.load("results/exp42c_best.npy")
        self.cache = {}
        self.runs = 0

    def state(self):
        sim, name = self.sim, self.fly.name
        x, y, _ = sim.get_body_positions(name)[self.th]
        _, qx, qy, _ = sim.get_body_rotations(name)[self.th]
        yaw = self.yaw(sim, self.fly, self.th)
        return np.array([x, y, yaw, 1-2*(qx*qx+qy*qy)])

    def reset(self):
        self.sim.reset()
        self.gait = self.gait_type(self.fly, self.pose, self.params)
        self.sim.warmup()
        self.turn = 0.
        self.start = self.state()
        self.runs += 1

    def advance(self, command):
        target, walking = command
        dt = self.sim.timestep
        steps = round(.05/dt)
        assert np.isclose(steps*dt, .05)
        for _ in range(steps):
            self.turn += (target-self.turn)*dt/.1
            angles, feet = self.gait.action_step(dt, drive=float(walking), turn=self.turn)
            self.sim.set_actuator_inputs(self.fly.name, self.mode, angles)
            self.sim.set_leg_adhesion_states(self.fly.name, feet)
            self.sim.step()
        x, y, angle, up = self.state()
        dx, dy, da = x-self.start[0], y-self.start[1], self.start[2]
        return np.array([dx*np.cos(da)+dy*np.sin(da), dy*np.cos(da)-dx*np.sin(da), angle-da, up])

    def step(self, commands):
        # Re-evaluate the sensor and controller at each step. Only reuse exact
        # physical command prefixes, replaying the prefix on a cache miss.
        if commands not in self.cache:
            if self.live != commands[:-1]:
                self.reset()
                for n, command in enumerate(commands[:-1], 1):
                    np.testing.assert_allclose(self.advance(command), self.cache[commands[:n]], atol=1e-8)
            self.cache[commands] = self.advance(commands[-1])
            self.live = commands
        return self.cache[commands]


def run(physics, bank, goal, arm):
    pose = np.array([0., 0., 0., 1.])
    commands, low, walking = (), 0, True
    initial = sense(pose, goal)
    trace = []
    physics.live = None
    for t in range(48):
        if t % 2 == 0:
            state = initial if arm == "frozen" else sense(pose, goal)
            sample = bank[state]
            target = (1 if sample[0] > 0 else -1)*(.8 if sample[1] > 0 and arm != "blind" else .2)
        count = sample[2+t%18]
        low = low+1 if count < 2 else 0
        walking = bool((walking and low < 2) or count >= 4)
        commands += ((target, walking),)
        pose = physics.step(commands)
        distance = np.linalg.norm(goal-pose[:2])
        trace.append([50*(t+1), *state, target, int(walking), *pose, distance])
        if distance <= 5:
            break
    return trace


def main(fresh):
    tag = "fresh" if fresh else "dev"
    data = np.load(f"results/exp49zl_{tag}.npy")
    physics = Physics()
    with open(f"results/exp49zl_{tag}.csv", "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow("seed side odor arm ms near right turn walking x y yaw up distance".split())
        for seed, side, odor, arm in product(range(10), range(2), range(2), ["matched", "opposite", "blind", "frozen"]):
            assignment = 2-odor if arm == "opposite" else 1+odor
            bank = data[seed, assignment, :, :, odor]
            trace = run(physics, bank, sources(side), arm)
            writer.writerows([[seed, side, odor, arm, *r] for r in trace])
            if arm == "frozen":
                stream.flush()
                print(seed, side, odor, physics.runs, len(physics.cache), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    main(parser.parse_args().fresh)
