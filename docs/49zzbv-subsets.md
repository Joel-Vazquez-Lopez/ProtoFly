# 49zzbv · Does bilateral detection survive disjoint receptor subsets?

## Plan before recording

Only six right LB3c cells in the local table have signed outputs, and all six were used in 49zzbp. A fully disjoint second 12-cell panel of the same subtype and side composition is unavailable. Test sensitivity to halving the active panel instead. Within each 49zzbp panel take alternating ranks in ascending root order on each side. Subset A takes ranks 1,3,5 and B takes 2,4,6. Each uses three left then three right cells at 100 Hz with the same first six Poisson streams, other streams disconnected. No disconnection of the CB0473 pathway.

Use LB3c and LB3d on the same eight 49zzw delivered forks. Assign A to histories 0,1,4,5 and B to 2,3,6,7 before observing responses. Require exact sniff and choice checks and trajectory, contact and score criteria from 49zzbp. Require all selected cells active and a ratio of overall mean subtype input totals within 0.9–1.1 in each subset. Require 7/8 LB3c hits, ≤1/8 LB3d positives, ≥3/4 hits and ≤1/4 false alarms per initial reward and separately per subset. Apply unchanged bilateral CB0573 (>0 each side) and MN9 (≥30) rules. Also report the paired CB0473 rule (>0 both) as exploratory. Record late PAM spikes. No threshold adjustment.

A pass warrants planning a separate closed-loop reward comparison. If a subset fails, identify the earliest difference between sensory cells, CB0473 and CB0573. Each history has only one subset. The reduced total stimulus and different histories limit interpretation of a failure. No claim of unseen receptor identities or native reward learning.

## Results

All 16 approaches verified. Each half passed for bilateral CB0573 with 4/4 LB3c detections and zero LB3d positives. Each initial reward also passed 4/4 and 0/4. The exploratory CB0473 pair had the same classification. MN9 produced no detections. Inactive panel members stayed silent. Active spike totals matched exactly between subtypes for each history, giving ratios of 1.0 in both halves.

| Subset | Active input total | LB3c CB0473 left / right | LB3c CB0573 left / right | PAM late LB3c / LB3d |
|---|---:|---:|---:|---:|
| A | 544 | 52.5 / 44.5 | 13.75 / 10.25 | 74.25 / 77.5 |
| B | 537.25 | 38.5 / 37.5 | 4.75 / 7.25 | 69 / 71 |

On LB3d both CB pairs stayed silent. Half B had a smaller mean response but the history assignment differs, so this does not isolate a causal subset effect. Continue with the [closed-loop comparison](49zzbw-live.md).

[Inputs](49zzbv-inputs.csv) · [Contacts](49zzbv-contacts.csv). Add `--subsets` to each 49zzbp recording command. Score with `.venv/bin/python experiments/05_learning/49zzbv_subsets.py`.
