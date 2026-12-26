"""Run after 49j_replay.py from root. Prints Markdown and writes two CSV tables in results/."""
import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra


def response(x):
    """x axes are condition, odour, trial, cell. Use sums for exact thresholds."""
    delta = x[1:] - x[0]
    change = delta.sum(axis=2)
    main = change[0, 0]
    consistent = (delta[0, 0] * np.sign(main) > 0).sum(axis=0) >= 2
    floor = consistent & (abs(main) >= 3)
    relay = floor & (abs(main) > np.maximum(abs(change[0, 1]), abs(change[1]).max(axis=0)))
    denom = np.maximum(3, x[0].sum(axis=1))
    motor = (floor & (5 * abs(main) >= denom[0]) &
             (10 * abs(change[0, 1]) < denom[1]) &
             (20 * abs(change[1]) <= denom).all(axis=0))
    return relay, motor


def routes(graph, sources, target):
    """Best bottleneck on the shortest path from each source to one target."""
    dist = dijkstra(abs(graph.T), indices=target, unweighted=True)
    width = np.zeros(len(dist))
    width[target] = np.inf
    step = {}
    depth = max((dist[s] for s in sources if np.isfinite(dist[s])), default=0)
    for layer in range(1, int(depth) + 1):
        for i in np.flatnonzero(dist == layer):
            a, b = graph.indptr[i:i + 2]
            width[i], step[i] = max(
                (min(abs(weight), width[j]), j)
                for j, weight in zip(graph.indices[a:b], graph.data[a:b])
                if dist[j] == layer - 1
            )
    for s in sources:
        path = [s]
        while path[-1] in step:
            path.append(step[path[-1]])
        yield path


def main():
    data = np.load("results/exp49j.npz")
    roots, x, src = data["roots"], data["counts"], data["sources"]
    groups = [src, data["other"], data["steering"], data["walking"]]
    pooled = np.stack([x[..., g].sum(axis=-1) for g in groups], axis=-1)
    original = [[314, 339, 125, 2], [291, 290, 132, 0]]
    lesion = [[215, 363, 128, 2], [295, 283, 132, 0]]
    np.testing.assert_array_equal(pooled.mean(axis=2).round(), [original, lesion, original])
    assert len(data["selected"]) == 113
    loss = x[0, 0] - x[1, 0]
    np.testing.assert_array_equal(loss[:, src].sum(axis=1), pooled[0, 0, :, 0] - pooled[1, 0, :, 0])
    total = loss.sum(axis=0)
    net = total[src].sum()
    ranked = sorted(src, key=lambda s: (-total[s], roots[s]))
    gross = total[src].clip(min=0).sum()
    cutoff = next(total[s] for i, s in enumerate(ranked)
                  if 5 * total[ranked[:i+1]].sum() >= 4 * gross)
    leaders = [s for s in ranked if total[s] >= cutoff]

    ann = pd.read_csv("../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv",
                      sep="\t", usecols=["root_id", "cell_type", "cell_class", "side"])
    ann = ann.set_index("root_id").reindex(roots)
    side = ann.side.fillna("?").to_numpy()
    labels = (ann.cell_type.fillna("unknown") + " " + ann.side.fillna("?").str[0].str.upper()).to_numpy()
    pre, post, signed = data["pre"], data["post"], data["signed"]
    keep = (signed != 0) & ~ann.cell_class.eq("Kenyon_Cell").to_numpy()[pre]
    graph = csr_matrix((signed[keep], (pre[keep], post[keep])), shape=(len(roots), len(roots)))
    duplicated = pd.Series(labels).duplicated(keep=False).to_numpy()
    for i in np.flatnonzero(duplicated):
        labels[i] += f" ({roots[i]})"
    active = np.diff(graph.indptr) > 0
    relay, motor = response(x)
    silent = ~x[:2, 0].any(axis=(0, 1))
    print("Net, gross, offsets, leading cells", net, gross, gross-net, labels[leaders])
    for mask in (side == "left", side == "right", active, ~active):
        print(len(src[mask[src]]), total[src[mask[src]]].sum())
    print("Control differs in", np.count_nonzero(x[2] != x[0]), "cell-trials")

    def row(name, block, extra=""):
        a, b, c = block
        paired = ", ".join(map(str, b[0] - a[0]))
        print(f"| {name} | {a[0].mean():.2f} → {b[0].mean():.2f} | {paired} | "
              f"{(b[1]-a[1]).mean():+.2f} | {(c[0]-a[0]).mean():+.2f} / "
              f"{(c[1]-a[1]).mean():+.2f} | {extra} |")

    for s in ranked:
        row(labels[s], x[..., s], f"{100 * total[s]/net:+.2f}%")

    examples = set()
    edges = []
    for group in groups[2:]:
        left, right = sorted(group, key=lambda i: side[i])
        assert (side[left], side[right]) == ("left", "right")
        for t in (left, right):
            row(labels[t], x[..., t], "pass" if motor[t] else "fail")
        row("L−R", x[..., left]-x[..., right])
        row("L+R", x[..., left]+x[..., right])
        for t in (left, right):
            incoming = set(graph[:, t].nonzero()[0])
            relays = set()
            for s in ranked:
                for r in sorted(incoming.intersection(graph[s].indices)):
                    relays.add(r)
                    edges.append((roots[s], roots[r], roots[t], graph[s, r], graph[r, t],
                                  bool(silent[r]), bool(relay[r]), s in leaders))
            ids = sorted(relays)
            print(labels[t], len(ids), silent[ids].sum(), relay[ids].sum())
            for path in routes(graph, leaders, t):
                print(labels[t], labels[path], [int(graph[i,j]) for i,j in zip(path, path[1:])])
                examples.update(path[1:-1])

    examples.update(np.flatnonzero(np.isin(roots, [720575940626694288, 720575940620918789,
                                                   720575940628627867])))
    for i in sorted(examples):
        row(labels[i], x[..., i], "silent" if silent[i] else "pass" if relay[i] else "fail")
    pd.DataFrame(edges, columns=["source", "relay", "target", "first", "second", "silent",
                                 "responsive", "leading"]).to_csv("results/49j_routes.csv", index=False)
    cells = sorted(set(src) | examples)
    included = np.union1d(roots[cells], np.array([e[:3] for e in edges]).ravel())
    ids = np.flatnonzero(np.isin(roots, included))
    table = ann.iloc[ids].copy()
    for k, condition in enumerate("ABC"):
        for o, odour in enumerate(("DM1", "DM4")):
            for j in range(3):
                table[f"{condition}_{odour}_{49004+j}"] = x[k, o, j, ids]
    table.to_csv("results/49j_counts.csv")


if __name__ == "__main__":
    main()
