"""49zm. Two separable samples per pose, single continuous body."""
import argparse
import csv
from importlib import import_module
from itertools import product

import numpy as np

loop = import_module("49zl_loop")


def select(samples, blind):
    index = int(samples[1][1] > samples[0][1])
    observation = samples[index]
    gain = .8 if blind or observation[1] > 0 else .2
    return index, observation, gain if observation[0] > 0 else -gain


def geometry(layout, shift=None):
    if shift is None:
        return np.stack([loop.sources(layout), loop.sources(1-layout)])
    angles = np.deg2rad([35, -65])*(1-2*shift)
    positions = np.array([18, 26])[:, None]*np.stack((np.cos(angles), np.sin(angles)), axis=1)
    return positions[[layout ^ shift, 1-(layout ^ shift)]]


def trial(physics, bank, goals, seed, arm, rotate=False):
    pose = np.array([0., 0., 0., 1.])
    initial = [loop.sense(pose, g) for g in goals]
    trace, commands, walking, low = [], (), True, 0
    physics.live = None
    for t in range(48):
        if t % 2 == 0:
            states = initial if arm == "frozen" else [loop.sense(pose, g) for g in goals]
            first = (seed+t//2) % 2
            order = [first, 1-first]
            current = bank[(seed+t//2)%10] if rotate else bank
            samples = [current[(*states[o], o)] for o in order]
            index, sample, target = select(samples, arm == "blind")
            selected = order[index]
        count = sample[2+t%18]
        low = low+1 if count < 2 else 0
        walking = bool((walking and low < 2) or count >= 4)
        commands += ((target, walking),)
        pose = physics.step(commands)
        distances = np.linalg.norm(goals-pose[:2], axis=1)
        trace.append([50*(t+1), *states[0], *states[1], selected, target, int(walking), *pose, *distances])
        if distances.min() <= 5:
            break
    return trace


def main(tag, shift=None, rotation=False):
    data = np.load(f"results/exp49zl_{tag}.npy")
    physics = loop.Physics()
    name = f"49zm_{tag}" if shift is None else f"49zn_{shift}"
    if rotation:
        name = "49zp_rotate"
    arms = ["live", "blind"] if shift is not None else ["live", "blind", "frozen"]
    with open(f"results/exp{name}.csv", "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow("seed layout reward arm ms near1 right1 near4 right4 selected turn walking x y yaw up d1 d4".split())
        for seed, layout, reward, arm in product(range(10), range(2), range(2), arms):
            goals = geometry(layout, shift)
            assignment = 0 if arm == "blind" else reward+1
            rotate = shift is not None or (rotation and arm != "frozen")
            bank = data[:, assignment] if rotate else data[seed, assignment]
            trace = trial(physics, bank, goals, seed, arm, rotate)
            writer.writerows([[seed, layout, reward, arm, *r] for r in trace])
            if layout == reward == 1 and arm == arms[-1]:
                stream.flush()
                print(seed, physics.runs, len(physics.cache), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    parser.add_argument("--shift", type=int, choices=[0, 1])
    args = parser.parse_args()
    main("fresh" if args.fresh or args.shift is not None else "dev", args.shift)
