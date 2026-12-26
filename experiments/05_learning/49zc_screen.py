"""49zc discovery. Run from repository root before fresh trials."""
from importlib import import_module
from functools import lru_cache

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

p = import_module("49z_policy")
LOCK = "docs/49zc-candidates.csv"


def pair(a, b):
    return np.stack((a[:, :, 0], b[:, :, 1]), axis=2)


def contrast(seeds, tag):
    a, b = [p.read("local_"+o, seeds, tag)[0] for o in p.trials.OD]
    return pair(a, b) - pair(b, a)


def screen():
    _, obs, kc, targets, (weights, *_) = p.train()
    detector = p.Detector(obs, weights, np.stack(list(p.ASSIGNMENTS.values())))
    origins = targets[[bool(m[2][0]) for m in detector.models]]
    assert len(origins) == 17
    with np.load("results/exp49j.npz") as r:
        roots, i, j, w = [r[k] for k in ("roots", "pre", "post", "signed")]
        cut = np.isin(roots[i], [720575940622161366, 720575940620541099]) & np.isin(j, r["walking"])
        assert cut.sum() == 4
        w[cut] = 0
    graph = csr_matrix((w, (i, j)), shape=(len(roots),)*2)
    graph.eliminate_zeros()
    dist = dijkstra(abs(graph), indices=origins, limit=3, min_only=True, unweighted=True)
    incoming = graph.T.tocsr()
    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t", usecols=["root_id", "cell_type", "cell_class", "super_class", "side"])
    ann = ann.set_index("root_id").reindex(roots).fillna("")
    group = ann.super_class.to_numpy()
    valid = (dist > 0) & (dist <= 3) & ~np.isin(group, ["", "sensory", "sensory_ascending"])
    valid &= ~ann.cell_class.isin(["MBON", "Kenyon_Cell"]).to_numpy()
    valid[kc] = False

    @lru_cache(None)
    def route(v):
        if dist[v] == 0:
            return np.inf, str(roots[v])
        row = incoming.getrow(v)
        return max((min(abs(int(weight)), route(u)[0]), f"{route(u)[1]} / {weight:+} / {roots[v]}")
                   for u, weight in zip(row.indices, row.data) if dist[u]+1 == dist[v])

    delta = contrast(p.SEEDS[6:], "49z")
    sign = np.where(delta.mean((0, 1, 2)) >= 0, 1, -1)
    score = (delta.mean(0)*sign).min((0, 1))
    hits = (delta.mean((1, 2))*sign > 0).sum(0)
    half = contrast(p.trials.TRANSFER_SEEDS, "49za").mean(0)
    rows = []
    for dn in (False, True):
        pool = valid & ((group == "descending") == dn)
        ok = pool & (score >= 2) & (hits >= 5)
        for depth in (1, 2, 3):
            print(dn, depth, (pool & (dist == depth)).sum(), (ok & (dist == depth)).sum())
        def rank(v):
            return -score[v], dist[v], roots[v]
        if dn and not ok.any():
            v = min(np.flatnonzero(pool), key=rank)
            print("nearest", roots[v], ann.iloc[v], score[v], hits[v], delta.mean(0)[..., v])
        for v in sorted(np.flatnonzero(ok), key=rank)[:4]:
            rows.append(dict(index=v, root=roots[v], name=ann.cell_type.iloc[v], side=ann.side.iloc[v],
                             descending=dn, sign=sign[v], depth=int(dist[v]), hits=hits[v],
                             minimum=score[v], half_min=(half[..., v]*sign[v]).min(), path=route(v)[1]))
    pd.DataFrame(rows).to_csv(LOCK, index=False)


if __name__ == "__main__":
    screen()
