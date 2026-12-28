# 49zzcd · Does reference-based KC efficacy transfer across policy archives?

## Plan before analysis

Apply the 49zza all-target fractional loss diagnostic to every recorded sample pair on 49zzw, 49zzam, both policies of 49zzap and both of 49zzbw. Use the fixed 49zzcb contact matrix with gain 4 and archived pretrial traces. Do not recenter for drive or use odour, side, contact or outcome to choose. Verify zero initial losses, strictly positive denominators, bounded scales and agreement with 49zzcb. Score ties as first slot per 49zza and report all ties. Compare with the recorded reader on episodes 2–6 per odour, returns per initial odour, joint late pairs per initial odour and minimum per history. Report offset +1 separately. Include all trials after taste mistakes.

Use 49zzbw policy 0 as a feedback-failure stress control, reported separately. For every other cohort require ≥17/20 early per odour, ≥3/4 returns per initial reward, ≥6/8 late pairs per initial reward, at least one per history and no reduction versus the original late total. If all pass, plan a live reference-based positive control on a new balanced schedule before attempting to approximate the operation with native spikes. Otherwise trace the failing histories. This calculation accesses unmodified synaptic weights and does not qualify as native action selection.

## Results

All five comparison policies passed the retrospective thresholds. The prespecified 49zzbw MN9 stress control failed with 0/16 late pairs under both readers. There were eight efficacy ties per cohort, all at the initial zero-memory sample. Scales and denominators passed, and the 49zzcb margins reproduced.

| Archive and policy | Efficacy early DM1 / DM4 | Returns DM1 / DM4 | Late spike reader → efficacy | Efficacy late by initial odour | +1 spike reader → efficacy |
|---|---|---|---|---|---|
| 49zzw | 20 / 18 | 4 / 3 | 13 → 16 | 8 / 8 | 6 → 5 |
| 49zzam | 20 / 20 | 4 / 4 | 12 → 15 | 7 / 8 | 4 → 3 |
| 49zzap MN9 | 18 / 20 | 3 / 4 | 14 → 16 | 8 / 8 | 4 → 5 |
| 49zzap CB0573 | 20 / 20 | 4 / 4 | 14 → 16 | 8 / 8 | 4 → 4 |
| 49zzbw MN9 | 11 / 9 | 2 / 1 | 0 → 0 | 0 / 0 | 0 → 0 |
| 49zzbw CB0573 | 20 / 20 | 4 / 4 | 9 → 15 | 8 / 7 | 4 → 5 |

Early counts are out of 20 per odour, returns out of four, late pairs out of 16 and first post-switch pairs out of eight. Each comparison cohort retained ≥1 late pair per history. These are frozen observations. The [live control](49zzce-control.md) recomputes trajectories and updates.

[Decisions](49zzcd-decisions.csv) · [Summary](49zzcd-summary.csv). Run `.venv/bin/python experiments/05_learning/49zzcd_efficacy.py`.
