"""49zh. Train once on historical simulations. Execute from repo root."""
from importlib import import_module

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

v = import_module("49zc_validate")
p = v.p
SEEDS = tuple(range(490301, 490311))
LOCK = "docs/49zh-weights.csv"
PATHS = "docs/49zh-routes.csv"


def ridge(x, y):
    center = x.mean(0)
    scale = np.maximum(1, x.std(0))
    z = (x-center)/scale
    beta = z.T @ np.linalg.solve(z@z.T + 10*np.eye(len(z)), y)
    return center, beta/scale


def discover():
    a, b = [np.concatenate([p.read(case, seeds, tag)[0] for seeds, tag in
                             [(p.SEEDS[6:], "49z"), (v.SEEDS, "49zc")]]) for case in v.CASES[1:]]
    delta = v.pair(a, b)-v.pair(b, a)
    sign = np.where(delta.mean((0, 1, 2)) > 0, 1, -1)
    margin = (delta.mean(0)*sign).min((0, 1))
    active = (margin >= .5) & ((delta.mean((1, 2))*sign > 0).sum(0) >= 12)
    _, obs, _, targets, (weights, *_) = p.train()
    detector = p.Detector(obs, weights, np.stack(list(p.ASSIGNMENTS.values())))
    origins = targets[[bool(m[2][0]) for m in detector.models]]
    origins = origins[active[origins]]
    with np.load("results/exp49j.npz") as r:
        roots, i, j, w = [r[k] for k in ("roots", "pre", "post", "signed")]
        cut = np.isin(roots[i], [720575940622161366, 720575940620541099]) & np.isin(j, r["walking"])
        keep = active[i] & active[j] & ~cut & (w != 0)
    graph = csr_matrix((w[keep], (i[keep], j[keep])), shape=(len(roots),)*2)
    dist, pred, _ = dijkstra(abs(graph), indices=origins, limit=4, min_only=True,
                             unweighted=True, return_predecessors=True)
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t", usecols=["root_id", "cell_type", "super_class", "side"])
    ann = ann.set_index("root_id").reindex(roots)
    dn = np.flatnonzero(ann.super_class == "descending")
    pool = sorted(dn[dist[dn] <= 4], key=lambda k: (-margin[k], roots[k]))
    print("Origins, active, reachable, descending", len(origins), active.sum(), len(pool), len(dn))
    rows = []
    for end in pool[:20]:
        path = [end]
        while pred[path[0]] >= 0:
            path.insert(0, pred[path[0]])
        assert path[0] in origins
        for step, k in enumerate(path):
            rows.append([roots[end], step, k, roots[k], ann.cell_type.iloc[k], ann.side.iloc[k], sign[k], margin[k]])
    pd.DataFrame(rows, columns="end step index root type side sign margin".split()).to_csv(PATHS, index=False)
    direct = pd.read_csv(v.s.LOCK).iloc[:4]["index"].to_numpy()
    assignment, seed, side, odor = np.indices((2, len(a), 2, 2)).reshape(4, -1)
    rows = []
    for name, ids in [("side", dn), ("descending", pool[:20]), ("direct", direct)]:
        if not len(ids):
            continue
        x = np.stack([a[..., ids], b[..., ids]]).reshape(len(side), -1)
        y = 1-2*side if name == "side" else np.where(assignment == odor, 1, -1)
        center, beta = ridge(x, y)
        rows.extend(zip([name]*len(ids), ids, roots[ids], center, beta))
    pd.DataFrame(rows, columns="model index root center beta".split()).to_csv(LOCK, index=False)


if __name__ == "__main__":
    discover()
