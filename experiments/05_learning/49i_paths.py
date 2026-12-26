"""49i. From the repository root run PYTHONPATH=src python experiments/05_learning/49i_paths.py"""
from collections import Counter

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

from protofly.connectome.network import NT_SIGN


def trace(graph, sources, target, labels, signs):
    # Reverse distances let us follow only edges that reduce distance by one.
    distance = dijkstra(graph.T, indices=target, unweighted=True)
    print(sorted(Counter(distance[sources].tolist()).items()))
    for i in sources[~np.isfinite(distance[sources])]:
        print("unreachable", labels[i], "sign", signs[i])
    hops = distance[sources].min()
    if not np.isfinite(hops):
        return
    width = np.zeros(graph.shape[0])
    width[target] = np.inf
    successor = {}
    for layer in range(1, int(hops) + 1):
        for i in np.flatnonzero(distance == layer):
            start, end = graph.indptr[i:i + 2]
            width[i], successor[i] = max(
                (min(count, width[j]), j)
                for j, count in zip(graph.indices[start:end], graph.data[start:end])
                if distance[j] == layer - 1
            )
    candidates = sources[distance[sources] == hops]
    i = max(candidates, key=width.__getitem__)
    print(labels[i], end="")
    while i != target:
        j = successor[i]
        print(f" --{signs[i]:+d}×{graph[i, j]}--> {labels[j]}", end="")
        i = j
    print()


def main():
    neurons = pd.read_csv("data/raw/flywire/neurons.csv.gz").set_index("root_id").sort_index()
    ann = pd.read_csv(
        "../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
        sep="\t", usecols=["root_id", "cell_type", "cell_class", "side"],
    ).set_index("root_id").reindex(neurons.index)
    edges = pd.read_csv("data/raw/flywire/connections_princeton.csv.gz",
                        usecols=["pre_root_id", "post_root_id", "syn_count"])
    pre = neurons.index.get_indexer(edges.pre_root_id)
    post = neurons.index.get_indexer(edges.post_root_id)
    keep = (pre >= 0) & (post >= 0) & (edges.syn_count.to_numpy() > 0)
    n = len(ann)
    graph = csr_matrix((edges.syn_count.to_numpy()[keep], (pre[keep], post[keep])), shape=(n, n))
    types = ann.cell_type.astype(str)
    pam = types.str.startswith("PAM").to_numpy()
    mbon = ann.cell_class == "MBON"
    counts = pd.Series(np.asarray(graph[pam].sum(axis=0)).ravel(), index=ann.index)
    totals = counts[mbon].groupby(types).sum()
    selected = totals[totals >= 100].index
    sources = np.flatnonzero(mbon & types.isin(selected))
    targets = np.flatnonzero(types.isin(["DNa02", "DNg100"]))
    print(graph.nnz, list(selected), len(sources), len(targets))
    assert len(selected) == 13 and set(types.iloc[targets]) == {"DNa02", "DNg100"}
    signs = neurons.nt_type.map(NT_SIGN).fillna(0).to_numpy(dtype=int)
    labels = (types + "/" + ann.side.fillna("?") + "/" + ann.index.astype(str)).to_numpy()
    for name, active, minimum in [
        ("recorded", np.ones(n, dtype=bool), 1),
        ("model", signs != 0, 1),
        ("no KC", (signs != 0) & (ann.cell_class != "Kenyon_Cell").to_numpy(), 1),
        ("model 10+", signs != 0, 10),
    ]:
        network = graph.copy()
        network.data[~np.repeat(active, np.diff(network.indptr)) | (network.data < minimum)] = 0
        network.eliminate_zeros()
        for target in targets:
            print(name, labels[target], end=" ")
            trace(network, sources, target, labels, signs)


if __name__ == "__main__":
    main()
