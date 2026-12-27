"""49zs. Sequential recognition followed by simultaneous sensory stimulation."""
import argparse
import csv
import gc
from importlib import import_module
from pathlib import Path

import numpy as np
from brian2 import Hz, ms, seed
from protofly.agents.conditional_readout import ConditionalReadout

loop = import_module("49zl_loop")
OD = ("DM1", "DM4")


def main(block):
    brain = import_module("49l_replay")
    mix = import_module("49r_mixture")
    policy = import_module("49z_policy")
    motor, pg, common = mix.lateral.prepare(brain, mix.add_common)
    roots = np.array(sorted(brain.index))
    models = [policy.prepare(brain, "local_"+o) for o in OD]
    sides = [brain.ann.set_index("root_id").side.reindex(roots[brain.glom[o]]).to_numpy() for o in OD]
    readout = ConditionalReadout("docs/49zk-weights.csv", brain.index, branch="mixed")
    del brain.nd, brain.cd, brain.circ, brain.pre_t, brain.post_t, brain.ann
    gc.collect()
    brain.net.store("start")
    body = loop.Physics()

    def stimulate(states, only=None):
        shared = np.zeros(len(common))
        for o, (near, right) in enumerate(states):
            scale = 1 if near else .5
            if only is not None and only != o:
                scale = 0
            side = ("left", "right")[right]
            brain.pgs[OD[o]].rates = np.where(sides[o] == side, 100, 20)*scale*Hz
            shared += np.where(common == side, 50, 10)*scale
        pg.rates = shared*Hz

    def observe(offset):
        cells = np.asarray(brain.mon.i[offset:])
        return np.bincount(cells, minlength=len(roots))

    def trial(sd, layout, assignment):
        goals = np.stack([loop.sources(layout), loop.sources(1-layout)])
        body.reset()
        brain.net.restore("start")
        seed(sd)
        order = [block, 1-block]
        predictions = [None, None]
        initial = [(0, layout), (0, 1-layout)]
        for o in order:
            brain.synapses.w_[models[0].edges] = models[0].base
            stimulate(initial, only=o)
            brain.net.run(100*ms)
            start = len(brain.mon.i)
            brain.net.run(200*ms)
            if assignment >= 0:
                models[assignment].apply_prefix(observe(start)[brain.kc])
            brain.net.run(700*ms)
            predictions[o] = readout.observe(observe(start))
        chosen = max(order, key=lambda o: predictions[o].match_score)
        direction = 1 if predictions[chosen].side_score > 0 else -1
        pose = np.array([0., 0., 0., 1.])
        walking, low, trace = True, 0, []
        for t in range(48):
            if t % 2 == 0:
                states = [loop.sense(pose, goal) for goal in goals]
                stimulate(states)
                offset = len(brain.mon.i)
                brain.net.run(100*ms)
                counts = observe(offset)
                cells = np.asarray(brain.mon.i[offset:])
                times = np.asarray(brain.mon.t[offset:]/ms)
                walk = np.histogram(times[np.isin(cells, motor[2:])],
                                    [2000+t*50, 2050+t*50, 2100+t*50])[0]
                assert walk.sum() == counts[motor[2:]].sum()
                diff = []
                for o in (0, 1):
                    identity = counts[brain.glom[OD[o]]]
                    diff.append(identity[sides[o] == "left"].mean()-identity[sides[o] == "right"].mean())
                if diff[chosen]:
                    direction = int(np.sign(diff[chosen]))
            count = walk[t%2]
            low = low+1 if count < 2 else 0
            walking = bool((walking and low < 2) or count >= 4)
            pose = body.advance((direction*.8, walking))
            distances = np.linalg.norm(goals-pose[:2], axis=1)
            trace.append([sd, layout, assignment, (t+1)*50, round(float(brain.net.t/ms)),
                          *states[0], *states[1], predictions[0].match_score, predictions[1].match_score,
                          chosen, *diff, direction, count, int(walking), *pose, *distances])
            if distances.min() <= 5:
                break
        return trace

    sd = 490901+block
    for layout in (0, 1):
        for assignment in (0, 1, -1):
            path = Path(f"results/exp49zs_{sd}_{layout}_{assignment}.csv")
            if path.exists():
                continue
            rows = trial(sd, layout, assignment)
            tmp = path.with_suffix(".tmp")
            with tmp.open("w", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(("seed layout assignment ms neural_ms near1 right1 near4 right4 score1 score4 "
                                 "chosen diff1 diff4 direction count walking x y yaw up d1 d4").split())
                writer.writerows(rows)
            tmp.replace(path)
            print(path.name, len(rows), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--block", type=int, required=True, choices=[0, 1])
    main(parser.parse_args().block)
