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


def trial(physics, bank, goals, seed, arm):
    pose = np.array([0., 0., 0., 1.])
    initial = [loop.sense(pose, g) for g in goals]
    trace, commands, walking, low = [], (), True, 0
    physics.live = None
    for t in range(48):
        if t % 2 == 0:
            states = initial if arm == "frozen" else [loop.sense(pose, g) for g in goals]
            first = (seed+t//2) % 2
            order = [first, 1-first]
            samples = [bank[(*states[o], o)] for o in order]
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


def main(tag):
    data = np.load(f"results/exp49zl_{tag}.npy")
    physics = loop.Physics()
    with open(f"results/exp49zm_{tag}.csv", "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow("seed layout reward arm ms near1 right1 near4 right4 selected turn walking x y yaw up d1 d4".split())
        for seed, layout, reward, arm in product(range(10), range(2), range(2), ["live", "blind", "frozen"]):
            goals = np.stack([loop.sources(layout), loop.sources(1-layout)])
            bank = data[seed, 0 if arm == "blind" else reward+1]
            trace = trial(physics, bank, goals, seed, arm)
            writer.writerows([[seed, layout, reward, arm, *r] for r in trace])
            if layout == reward == 1 and arm == "frozen":
                stream.flush()
                print(seed, physics.runs, len(physics.cache), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    main("fresh" if parser.parse_args().fresh else "dev")
