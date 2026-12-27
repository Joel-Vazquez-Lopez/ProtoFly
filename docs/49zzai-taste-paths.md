# 49zzai · Trace sensory input to PAM

## Conditional plan before evaluating contact recordings

If 49zzah fails the PAM spike gate, use its paired final 900 ms counts to trace all excitatory paths up to three edges from the 20 stimulated taste cells to PAM. Use the existing signed 49j graph. Require at least five signed contacts per link, remove the four disabled links and forbid repeated vertices, internal PAM cells and internal stimulated cells. Exclude KC outputs to avoid changed weights. Report all reachable PAM cells and sides. These selected paths do not exhaust the full network.

At each cell require a positive sugar-minus-empty spike difference in at least 7/8 pairs with at least 3/4 per initial reward and a mean difference of at least one spike. Count paths by first failing node and classify silence (zero spikes across both conditions) separately. Report cumulative reach via passing prefixes and effective input at PAM. For each PAM sum the paired spike difference of each distinct immediate predecessor on these paths multiplied by its contact count, once per edge. Compare this to the remaining signed inputs using all active links in the model. Check there are no modified KC to MBON inputs to the PAM cells. No divisive normalization or path weighting by length.

Call a PAM cell consistently driven by the selected routes with positive mean route input and the same directional criteria. Apply the same rule to net input. Report how many consistently driven cells have opposing remaining input offsetting at least half the mean route difference, retain consistent net input, or remain silent. Contact products are a proxy without timing. Do not equate them with membrane potential or infer a causal route. Use these results to distinguish weak recruitment upstream from failure at the final cell. Do not change any gain or wiring.

## Results

The 719 paths reached 102 distinct PAM cells anatomically (67 left, 35 right). All 17 taste sources represented on these paths passed. Nine first relays passed, each with a sugar increase on 8/8 pairs. No second step passed. Counts below describe paths sharing cells. The columns refer to the hemisphere of the PAM endpoint.

| First failure | Left endpoint | Right endpoint | Distinct failing cells |
|---|---:|---:|---:|
| First relay, silent | 138 | 22 | 6 |
| Second relay, silent | 168 | 289 | 8 |
| Second relay, active | 102 | 0 | 1 |

Two paths had two edges and both failed at the first relay. The other 717 had three edges. Left CB0546 ending 544 was the one active second relay among the first failures. It rose from 0 to 1.25 mean spikes but increased on 6/8 pairs. None of the 307 PAM cells received consistent input from the selected routes. Therefore no consistently driven cell met the cancellation, net drive or silence subcriteria. Across all inputs eight PAM cells had consistent positive net estimates (five left, three right), including four left cells on the selected routes. None passed the spike criterion.

The bilateral CB0573 pair rose from zero to 40.875 left and 48.5 right mean spikes. This motivates [other contact tests](49zzaj-taste-check.md). Detecting taste upstream leaves dopamine recruitment open.

Run `.venv/bin/python experiments/05_learning/49zzai_taste.py` with the 49j graph, local annotations and 49zzah counts. [Paths](49zzai-paths.csv) · [Nodes](49zzai-nodes.csv) · [Input summaries](49zzai-input.csv) · [All input differences](49zzai-pairs.csv). The first failure index starts at zero for sensory cells.
