"""49zr. One uninterrupted brain and body per approach after initial sampling."""
import argparse
import csv
import gc
from importlib import import_module
from itertools import product
from pathlib import Path

import numpy as np
from brian2 import Hz, ms, seed
from protofly.agents.conditional_readout import ConditionalReadout

loop = import_module("49zl_loop")


def main(block):
    brain = import_module("49l_replay")
    mix = import_module("49r_mixture")
    policy = import_module("49z_policy")
    motor, pg, common = mix.lateral.prepare(brain, mix.add_common)
    roots = np.array(sorted(brain.index))
    models = [policy.prepare(brain, "local_"+o) for o in ("DM1", "DM4")]
    sides = {o: brain.ann.set_index("root_id").side.reindex(roots[brain.glom[o]]).to_numpy()
             for o in ("DM1", "DM4")}
    readout = ConditionalReadout("docs/49zk-weights.csv", brain.index, branch="mixed")
    del brain.nd, brain.cd, brain.circ, brain.pre_t, brain.post_t, brain.ann
    gc.collect()
    brain.net.store("start")
    body = loop.Physics()

    def rates(odor, state):
        near, right = state
        scale = 1 if near else .5
        side = ("left", "right")[right]
        brain.pgs[odor].rates = np.where(sides[odor] == side, 100, 20)*scale*Hz
        pg.rates = np.where(common == side, 50, 10)*scale*Hz

    def observe(start, offset):
        times = np.asarray(brain.mon.t[offset:]/ms)
        cells = np.asarray(brain.mon.i[offset:])
        counts = np.bincount(cells[times >= start], minlength=len(roots))
        t = times[np.isin(cells, motor[2:])]
        end = float(brain.net.t/ms)
        walk = np.histogram(t, [end-100, end-50, end])[0]
        return counts, walk

    def trial(sd, side, o, arm):
        odor = ("DM1", "DM4")[o]
        assignment = 1-o if arm == "opposite" else o
        goal = loop.sources(side)
        state = (0, side)
        body.reset()
        brain.net.restore("start")
        seed(sd)
        rates(odor, state)
        model = models[assignment]
        model.before()
        brain.net.run(300*ms)
        prefix = observe(100, 0)[0][brain.kc]
        model.after(prefix, sd, o, side, "49zq_far")
        brain.net.run(700*ms)
        counts, walk = observe(100, 0)
        name = ("local_DM1", "local_DM4")[assignment]
        with np.load(f"results/exp49zq_far_{name}_{sd}.npz") as r:
            np.testing.assert_array_equal(counts, r["counts"][side, o])
            np.testing.assert_array_equal(walk, r["windows"][side, o, 2:, -2:].sum(0))
        prediction = readout.observe(counts)
        gain = .8 if prediction.match_score > 0 else .2
        direction = 1 if prediction.side_score > 0 else -1
        walking, low, trace = True, 0, []
        for t in range(48):
            if t and t % 2 == 0:
                if arm != "frozen":
                    state = loop.sense(pose, goal)
                    rates(odor, state)
                offset = len(brain.mon.i)
                brain.net.run(100*ms)
                counts, walk = observe(0, offset)
                identity = counts[brain.glom[odor]]
                diff = identity[sides[odor] == "left"].mean()-identity[sides[odor] == "right"].mean()
                assert np.isfinite(diff)
                if diff:
                    direction = int(np.sign(diff))
            else:
                if t == 0:
                    diff = prediction.side_score
            count = walk[t%2]
            low = low+1 if count < 2 else 0
            walking = bool((walking and low < 2) or count >= 4)
            pose = body.advance((direction*gain, walking))
            distance = np.linalg.norm(goal-pose[:2])
            trace.append([sd, side, o, arm, (t+1)*50, round(float(brain.net.t/ms)), *state,
                          prediction.match_score, diff, gain*direction, count, int(walking), *pose, distance])
            if distance <= 5:
                break
        return trace

    for side, o, arm in product(range(2), range(2), ("matched", "opposite", "frozen")):
        sd = 490801+block
        path = Path(f"results/exp49zr_{sd}_{side}_{o}_{arm}.csv")
        if path.exists():
            continue
        rows = trial(sd, side, o, arm)
        tmp = path.with_suffix(".tmp")
        with tmp.open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow("seed side odor arm ms neural_ms near right match direction turn count walk x y yaw up distance".split())
            writer.writerows(rows)
        tmp.replace(path)
        print(path.name, len(rows), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--block", type=int, required=True, choices=[0, 1])
    main(parser.parse_args().block)
