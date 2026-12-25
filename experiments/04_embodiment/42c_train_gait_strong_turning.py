"""Experiment 42c (docs/embodiment.md): stronger turning. As 42b but turn commands +-1.0 with the heading reward capped at 1.5 rad (86 deg) per 1 s, from 42b's best; 30 generations.

Why: the exp. 42 gait, trained on straight walking only, drifted 25 deg right at turn 0 and did not turn right at
turn -0.5 (heading +2 deg after 2 s), so brain steering could not act. Same gait structure and ES as exp. 42
(starting from exp. 42's best), 30 generations. Score = straight run (turn 0, 1 s): forward mm - 0.5 |lateral| -
10 |heading change in rad| ; plus for turn +0.6 and -0.6 (1 s each): +5 x heading change in the commanded direction
(capped at 0.6 rad), and - 5 x |left turn - right turn| asymmetry; -5 per run below 0.3 mm or tilted past 60 deg;
- 0.02 sum(params^2). Best -> results/exp42b_best.npy.
"""
import csv, os, numpy as np
from multiprocessing import Pool
N_GEN, POP, ELITE, SIGMA0, WORKERS = int(os.environ.get('E42_GEN', 30)), 16, 4, 0.05, 4
_sf = None

def score(params):
    global _sf
    from protofly.agents.nmf_gait import build_sim, evaluate
    if _sf is None: _sf = build_sim()
    try:
        out = {}
        for tn in (0.0, 1.0, -1.0):
            fx, ly, z, up = evaluate(params, 1.0, sim_fly_pose=_sf, turn=tn); out[tn] = (fx, ly, z, up, evaluate.last_dyaw)
    except Exception:
        return -50.0, (np.nan,) * 5
    s = out[0.0][0] - 0.5 * abs(out[0.0][1]) - 10 * abs(out[0.0][4])
    left, right = out[1.0][4], -out[-1.0][4]
    s += 5 * min(left, 1.5) + 5 * min(right, 1.5) - 5 * abs(left - right)
    s -= 5 * sum((o[2] < 0.3) or (o[3] < 0.5) for o in out.values()) + 0.02 * float(np.sum(np.square(params)))
    return s, (out[0.0][0], out[0.0][4], left, right, min(o[3] for o in out.values()))

if __name__ == '__main__':
    rng = np.random.default_rng(4243); mean = np.load('results/exp42b_best.npy'); sigma = SIGMA0
    best = (-np.inf, None, None)
    with Pool(WORKERS) as pool, open('results/exp42c_log.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['gen', 'best_score', 'fwd_mm', 'straight_dyaw', 'left_rad', 'right_rad', 'min_up', 'sigma'])
        for g in range(N_GEN):
            cand = mean + sigma * rng.standard_normal((POP, mean.size)); cand[0] = mean
            res = pool.map(score, list(cand)); sc = np.array([r[0] for r in res]); order = np.argsort(-sc)
            if sc[order[0]] > best[0]: best = (sc[order[0]], cand[order[0]].copy(), res[order[0]][1])
            mean = cand[order[:ELITE]].mean(axis=0); sigma *= 0.97
            w.writerow([g, round(best[0], 3), *[round(v, 3) for v in best[2]], round(sigma, 4)]); f.flush()
            print(g, 'best', round(best[0], 2), 'fwd, straight dyaw, left, right, min up:', [round(v, 2) for v in best[2]], flush=True)
            np.save('results/exp42c_best.npy', best[1])
