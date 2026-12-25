"""Experiment 42 (docs/embodiment.md): train ProtoFly's own gait for the NeuroMechFly body.

Gait structure fixed from published fly walking (protofly.agents.nmf_gait): tripod, 10 Hz, stance 60%.
Trained: 42 amplitudes (3 leg pairs x 7 joints x stride/lift), by a simple evolution strategy
(population 16, top 4 recombined, step size 0.08 decaying 3% per generation, 40 generations, seed 42).
Score of one 1 s run: forward displacement (mm) - 0.5 |lateral| - 5 if thorax below 0.3 mm or tilted past 60 deg
- 0.02 * sum(params^2). Best parameters -> results/exp42_best.npy; log -> results/exp42_log.csv.
    .venv-body/bin/python experiments/04_embodiment/42_train_gait.py
"""
import csv, os, numpy as np
from multiprocessing import Pool

N_GEN, POP, ELITE, SIGMA0, WORKERS = int(os.environ.get('E42_GEN', 40)), 16, 4, 0.08, 4
_sf = None

def score(params):
    global _sf
    from protofly.agents.nmf_gait import build_sim, evaluate
    if _sf is None: _sf = build_sim()
    try:
        fx, ly, z, up = evaluate(params, 1.0, sim_fly_pose=_sf)
    except Exception:
        return -10.0, (np.nan,) * 4
    bad = (z < 0.3) or (up < 0.5)
    return fx - 0.5 * abs(ly) - 5.0 * bad - 0.02 * float(np.sum(np.square(params))), (fx, ly, z, up)

if __name__ == '__main__':
    from protofly.agents.nmf_gait import N_PARAMS
    rng = np.random.default_rng(42); mean = np.zeros(N_PARAMS); sigma = SIGMA0
    best = (-np.inf, None, None)
    with Pool(WORKERS) as pool, open('results/exp42_log.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['gen', 'best_score', 'gen_best_score', 'fwd_mm', 'lat_mm', 'z_mm', 'up', 'sigma'])
        for g in range(N_GEN):
            cand = mean + sigma * rng.standard_normal((POP, N_PARAMS)); cand[0] = mean
            res = pool.map(score, list(cand))
            sc = np.array([r[0] for r in res]); order = np.argsort(-sc)
            if sc[order[0]] > best[0]: best = (sc[order[0]], cand[order[0]].copy(), res[order[0]][1])
            mean = cand[order[:ELITE]].mean(axis=0); sigma *= 0.97
            w.writerow([g, round(best[0], 3), round(sc[order[0]], 3), *[round(v, 3) for v in res[order[0]][1]], round(sigma, 4)]); f.flush()
            print(g, 'best', round(best[0], 3), 'gen', round(sc[order[0]], 3), 'fwd/lat/z/up', [round(v, 2) for v in res[order[0]][1]], flush=True)
            np.save('results/exp42_best.npy', best[1])
