# 49zzdc · Can an active detector target reach PAM through another relay?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Use the 41 distinct CB0573 targets that passed both cohorts in 49zzcv. Enumerate simple three-edge positive paths from each CB0573 through one of these responsive targets and one additional relay to any of the 307 recorded PAM roots. Preserve the signed graph and exclude modified KC outputs, stimulated roots, detector cells and PAM roots from internal positions. Require strictly positive edge weights. Include weak edges and report separately paths with every weight ≥5.

Verify the first relay classifications from 49zzcv. For each distinct second relay score late LB3c minus LB3d counts using the same paired criterion in each cohort separately (mean ≥1 spike, positive in ≥7/8 and ≥3/4 per initial reward). Report path counts by detector and final hemisphere, distinct endpoints and distinct second relays, silence versus inconsistent response. For each passing relay report endpoint responses with the same gate. A passing second relay justifies targeted follow-up even if PAM fails. No claim of causation or recruitment from anatomical paths. If no relay passes, distinguish structural gaps from silent routes before considering other reward mechanisms.

## Results

Ten paths from three reliable first targets reached nine distinct PAM endpoints through three second relays. Every edge had weight ≥5. From left CB0573, seven paths reached seven left endpoints and two reached two right endpoints. From right CB0573 one reached a shared left endpoint. No right-to-right route passed the anatomical filters.

All three second relays (left CB0546, left CB0631 and right CB0114) and all nine endpoints were silent across the 32 late windows. These paths exist anatomically but fail at the second relay. [Paths](49zzdc-paths.csv) · [Counts](49zzdc-cells.csv) · [All lengths](49zzdd-reach.md). Run `.venv/bin/python experiments/05_learning/49zzdc_longer.py` with the original recordings and graph.
