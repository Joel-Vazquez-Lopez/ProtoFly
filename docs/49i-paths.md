# 49i · Can the model carry a signal to the descending neurons?

## Plan and decision rule · written before analysis

Use the same 13 PAM-associated MBON types as [49h](learning.md), selected by at least 100 incoming PAM synapses per type. Trace each cell separately to each DNa02 and DNg100 cell. Use the same brain graph as 49h, without the body experiment's diagnostic lesion. Sum synapses by directed pair. Compare recorded edges with edges retained after dropping zero transmitter signs in the model. The hand-set ×5 gain and selective deletion in 49h affect Kenyon cell inputs, so also check whether any shortest model route requires a Kenyon cell as a relay.

For each target report counts of sources by minimum hop distance, including unreachable sources. A target passes structural reachability if any source reaches it in the model. Call a route short at three edges or fewer (a descriptive cutoff). For each target show a shortest route maximising the weakest synapse count among equally short routes, with model signs. Repeat reachability with at least 10 synapses per edge as a hand-set sensitivity check.

If all targets pass via short routes independent of Kenyon cells, reject a complete wiring gap and prioritise a trial-level activity audit. If any fail, check missing labels or longer routes first. Connectivity cannot establish whether the MBONs that changed fired along these paths, whether opposing inputs cancelled or whether left and right changed differently.

## Result · 26 December 2026

**All four targets pass.** Of the 30 source cells, 28 can reach every target in the model. There are no direct connections. Each target has at least four two-edge routes from distinct sources even with the 10-synapse cutoff. A complete wiring gap cannot explain 49h.

The recorded graph has 3,732,460 directed pairs. Each entry below counts source cells by shortest distance in the order **2 edges / 3 edges / 4 edges / unreachable**. Removing all Kenyon cell outputs gave the same distances as the model, so the selective KC deletion in 49h cannot remove all shortest paths.

| Target | Recorded | Model | Model, ≥10 per edge |
|---|---|---|---|
| DNa02 right | 15 / 15 / 0 / 0 | 13 / 15 / 0 / 2 | 6 / 21 / 1 / 2 |
| DNa02 left | 12 / 18 / 0 / 0 | 11 / 15 / 2 / 2 | 5 / 18 / 5 / 2 |
| DNg100 left | 10 / 20 / 0 / 0 | 10 / 18 / 0 / 2 | 4 / 17 / 7 / 2 |
| DNg100 right | 12 / 17 / 1 / 0 | 12 / 15 / 1 / 2 | 4 / 16 / 8 / 2 |

The same two cells lose every route. Left MBON05 (`720575940621164720`) and left MBON03 (`720575940624694503`) receive sign zero from the [model's transmitter mapping](../src/protofly/connectome/network.py). Their spikes count toward the pooled response but cannot affect downstream cells in this model.

### Shortest routes with the largest minimum edge count

Signs follow the model. Magnitudes are synapse counts. These examples do not measure transmission during an odour trial.

| Source | First edge | Relay | Second edge | Target |
|---|---:|---|---:|---|
| MBON26 right | +311 | LAL051 right | −127 | DNa02 right |
| MBON27 right | +149 | DNa03 left | +309 | DNa02 left |
| MBON27 left | +23 | DNbe003 right | +148 | DNg100 left |
| MBON27 left | +23 | DNbe003 right | +172 | DNg100 right |

**Next check.** Break the 49h spike change down by cell and trial, starting with the two zero-output cells. Compare active sources with their relays and the left and right targets separately. The pooled totals cannot tell us whether the change occurred in connected cells or whether opposite changes cancelled. Learning remains blocked.

Run the [trace](../experiments/05_learning/49i_paths.py) in the brain environment with the [local data](../README.md#run-locally).

```sh
PYTHONPATH=src python experiments/05_learning/49i_paths.py
```
