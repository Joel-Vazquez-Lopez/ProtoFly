# 49zzde · Can decreases and negative edges bridge the sustained-response gap?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Use 49zzdd exclusions and both archived cohorts. Classify each intermediate as increasing or decreasing only if the corresponding paired difference has mean ≥1 spike, positive in ≥7/8 and ≥3/4 per initial reward separately in both cohorts. Require the two CB0573 sources to increase. Propagate through a signed edge only when the upstream response sign times edge sign equals the downstream response sign. Permit any final edge to the recorded PAM set and report the predicted direction separately. Stop at PAM. No depth cutoff.

Verify the all-positive restriction matches 49zzdd. For each detector report increasing and decreasing intermediates, distinct PAM endpoints by hemisphere and predicted sign, and whether the endpoint passes in that direction. Retain one shortest witness per reachable endpoint and sign. Any endpoint with matching replicated response is a candidate for causal testing. If no endpoint qualifies but a sign-consistent prefix reaches PAM, inspect its final synaptic input. Otherwise prioritize a time-resolved test over another static path search. No graph changes.

## Results

The positive-only control reproduced 148 and 144 reachable intermediates with no PAM endpoint. Including signed decreases reached 160 increasing and 173 decreasing intermediates from the left detector, and 156 increasing and 173 decreasing intermediates from the right. Each reached the same three left and two right PAM cells. All predicted a decrease. No endpoint showed a replicated firing decrease. This is a sign-consistent anatomical association only.

[Counts](49zzde-summary.csv) · [Shortest paths](49zzde-paths.csv) · [Nodes](49zzde-nodes.csv) · [Edges](49zzde-edges.csv) · [Terminal inputs](49zzdf-endpoints.md). Run `.venv/bin/python experiments/05_learning/49zzde_signed.py` with the original recordings and graph.
