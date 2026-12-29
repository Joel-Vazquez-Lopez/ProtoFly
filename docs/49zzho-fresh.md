# 49zzho · Frozen reward detection on fresh contact seeds

## Plan before seed generation

Repeat the 16 49zzff fork approaches with unchanged weights, geometry, receptor protocol and memory. Require exact original full LB3c spike replay first. Use fresh contact seeds 519101–108 for co and 519201–208 for cs, checking against published seed columns before committing. Within each history restore the same contact state and use one new seed across full, half rate, alternating receptor subsets A and B on each panel, and omission. Save effective counts and timings of the three sources plus the original detector and receptor checks. Verify commanded rates, active receptor responses and matched input totals as in 49zzff. Stop on baseline mismatch. Two low-priority workers, separate cohorts.

Primary rule is weighted arrival sum strictly above 60 before one second (19-tick delay). Keep the 49zzhn three perfect reduced rules as fixed comparators and the late bilateral CB0573 two-spike rule as reference. No refitting. Require ≥7/8 LB3c hits with ≥3/4 per initial reward for each arm and cohort, zero false alarms across all LB3d and omission trials. Report every error, ties, crossing latencies, and 500 ms outcomes separately. Fresh contact noise on reused approaches is not independent behavioral validation. If a failure occurs, distinguish reduced reward responses from control overlap without changing the rule. A pass warrants independent approaches.

## Results · passed at one second

All 16 original full LB3c records reproduced before reseeding. The 144 fresh contacts passed the dose and matching checks. The fixed three-cell rule detected 16/16 rewards at full strength, 16/16 at half rate, 16/16 on A and 16/16 on B. No LB3d or omission contact crossed. Reward scores ranged from 122 to 675, LB3d from 0 to 48 and omission was zero. There were no ties at 60.

| Detector | Hits by 500 ms | Hits by one second | Median detection time |
|---|---:|---:|---:|
| Right CB0542 | 45/64 | 64/64 | 367.50 ms |
| With left CB0573 | 53/64 | 64/64 | 276.55 ms |
| With right CB0573 | 58/64 | 64/64 | 249.05 ms |
| All three | 60/64 | 64/64 | 207.45 ms |
| Original bilateral | 57/64 | 63/64 | 233.70 ms |

Every rule had zero false alarms on 80 controls at both durations. All failed at least one group by 500 ms. The trio's four early misses occurred on B. At one second the original detector missed cs history 6 on B but still passed the stated minimum. The new rules use contact arrivals and the original uses late emissions. Repeated arms within a history share its approach and seed. [49zzhp](49zzhp-walks.md) tests independent approaches.

Run experiments/05_learning/49zzho_fresh.py once with argument co and once with cs in the body environment, then 49zzho_score.py. [Seeds](49zzho-seeds.csv) · [Replay](49zzho-replay.npz) · [Trials](49zzho-trials.csv) · [Group checks](49zzho-groups.csv) · [Summary](49zzho-summary.csv). A negative latency denotes no detection. Tie counts apply only at one second for weighted rules.
