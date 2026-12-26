"""49s. Replay brain windows with the 42c gait. See docs/49s-body.md."""
import argparse
from pathlib import Path

import numpy as np
from flygym.anatomy import BodySegment
from flygym.compose import ActuatorType
from protofly.agents.nmf_gait import Gait, build_sim, _yaw

CASES = ("49o_DM1", "49o_DM4", "49o_broad", "49r_DM1", "49r_DM4", "49t_DM1", "49t_DM4", "49w_DM1", "49w_DM4")


def trajectory(model, params, windows, *, steering=None):
    sim, fly, pose = model
    th = fly.get_bodysegs_order().index(BodySegment("c_thorax"))
    sim.reset()
    gait = Gait(fly, pose, params)
    sim.warmup()
    walking, low, turn = True, 0, 0.
    steps = int(.05 / sim.timestep)
    assert np.isclose(steps * sim.timestep, .05)

    def state():
        x, y, _ = sim.get_body_positions(fly.name)[th]
        _, qx, qy, _ = sim.get_body_rotations(fly.name)[th]
        return [x, y, _yaw(sim, fly, th), 1-2*(qx*qx + qy*qy)]

    points = [state()]
    for left, right, wl, wr in windows.T:
        drive = min(1, (wl + wr) / 8)
        target = np.clip(.4 * (left - right), -1, 1) if steering is None else steering
        low = low + 1 if drive < .25 else 0
        if walking and low >= 2:
            walking = False
        elif not walking and drive >= .5:
            walking = True
        for _ in range(steps):
            turn += (target - turn) * sim.timestep / .1
            angles, feet = gait.action_step(sim.timestep, drive=float(walking), turn=turn)
            sim.set_actuator_inputs(fly.name, ActuatorType.POSITION, angles)
            sim.set_leg_adhesion_states(fly.name, feet)
            sim.step()
        points.append(state())
    return np.array(points)


def report(name, points):
    assert points.shape == (6, 2, 19, 4) and np.isfinite(points).all()
    for j, side in enumerate(("L", "R")):
        p = points[:, j]
        yaw = np.unwrap(p[..., 2], axis=1)
        delta = yaw[:, -1] - yaw[:, 0]
        toward = delta if j == 0 else -delta
        wins = (toward > 0).sum()
        distance = np.linalg.norm(np.diff(p[..., :2], axis=1), axis=-1).sum(axis=1).mean()
        up = p[:, 1:, 3].min()
        passed = wins >= 5 and toward.mean() >= .1 and distance >= 5 and up >= .8
        values = ", ".join(f"{n:+.2f}" for n in delta)
        print(f"| {name} {side} | {values} | {delta.mean():+.3f} | {wins}/6 | "
              f"{distance:.2f} | {up:.3f} | {'pass' if passed else 'fail'} |", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("cases", nargs="+", choices=CASES)
    args = parser.parse_args()
    model = build_sim()
    params = np.load("results/exp42c_best.npy")
    for name in args.cases:
        path = Path(f"results/exp49s_{name}.npz")
        with np.load(f"results/exp{name}.npz") as rec:
            windows, seeds = rec["windows"], rec["seeds"]
        if not path.exists():
            points = np.array([[trajectory(model, params, row) for row in pair] for pair in windows])
            np.savez_compressed(path, points=points, windows=windows, seeds=seeds)
        with np.load(path) as saved:
            np.testing.assert_array_equal(saved["windows"], windows)
            np.testing.assert_array_equal(saved["seeds"], seeds)
            report(name, saved["points"])
