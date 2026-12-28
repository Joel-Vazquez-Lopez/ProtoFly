# 49zzdd · Is there any sustained positive route to an active PAM cell?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Avoid extending the path search one hop at a time. On the recorded signed graph, compute the directed positive reachability closure from each CB0573 using only intermediate roots that pass the 49zzcv paired late increase criterion in both cohorts. Exclude modified KC outputs, stimulated roots, detector re-entry and internal PAM cells. A recorded PAM may be an endpoint regardless of response. Use all positive weights and no depth cutoff. Verify the direct passing sets against 49zzcv. Report shortest distances and endpoints by side. As diagnostic controls repeat allowing any intermediate with at least one LB3c late spike in each cohort, then unrestricted intermediate activity. Verify every witness path.

A route is a functional candidate only if every intermediate passes and the endpoint itself passes the same paired criterion in both cohorts. Report whether a reliable prefix contacts a late-active PAM even if the endpoint fails. If none do, separate failure to propagate a sustained increase from lack of anatomical access. This search cannot test inhibitory, transient, mixed-sign or non-spiking signalling.

## Results

Neither detector reached a recorded PAM endpoint using only intermediates with a replicated late increase. This holds at every path length in the filtered positive graph. The relaxed controls confirm anatomical access and illustrate how much the result depends on requiring a sustained response.

| Allowed intermediate activity | Reachable intermediates from left / right | PAM endpoints from each detector, left / right | Endpoints active on LB3c in both cohorts |
|---|---:|---:|---:|
| Replicated increase | 148 / 144 | 0 / 0 | 0 |
| Any LB3c spike in both cohorts | 7,043 / 7,040 | 82 / 82 | 8 |
| Unrestricted | 120,225 / 120,226 | 139 / 142 | 8 |

Three of the eight active endpoints were left and five right. None passed the paired increase criterion. Relaxed active paths required at least three edges from the left detector and four from the right. Reachability is not evidence that the measured spikes travelled together in time. A next test should ask whether mixed signs convey a reliable contrast.

[Reachable counts](49zzdd-counts.csv) · [Shortest witness paths](49zzdd-paths.csv). Run `.venv/bin/python experiments/05_learning/49zzdd_reach.py` with the original recordings and graph. The output lists one shortest path per reachable endpoint and detector in each condition. The reliable condition has no such rows.
