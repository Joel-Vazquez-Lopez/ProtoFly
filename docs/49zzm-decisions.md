# 49zzm · How often does the second hemisphere change a decision?

## Plan before analysis

The first three 49zzl episodes per history were visible during planning. Compare the original full score with its right-only component on the same recorded observations across 49zzc, 49zzf, 49zzh and 49zzl. This includes both directions of data collection. In 49zzl only the right component determined walking. The other three experiments used the full score. No change to trajectories, eligibility or subsequent observations.

Report the right and left contributions to the target margin for each learning and no-update pair. Require exact live score reconstruction within 1e-7. In each acquisition plus late window, count right-only wins lost when left evidence is added, losses rescued by adding left evidence, and ties. Separately report omission and return. Call interference consistent only if losses strictly exceed rescues in each of the three stronger-modulation cohorts, with at least four net losses combined. Also report net differences split by DM1 location and intended odour. Do not treat repeated observations as independent. Test whether right-only itself clears ≥10/11 and all four omission and return choices in every stronger cohort. Treat these as diagnostic conditions on recorded histories. Neither retrospective agreement nor restricting a readout establishes that suppressing neurons would improve performance.

## Results

All scores reconstructed. **Consistent interference failed.** In the three stronger cohorts there were two net losses in the acquisition and late windows, both in 49zzh with DM1 intended, one per layout. In the omission and return window there were also two net losses, both in 49zzh with DM1 on the right, one per intended odour. No ties or rescues occurred in either window.

| Cohort | Right / full out of 11 | Right / full controls out of 11 | Right / full out of 4 for omission and return |
|---|---|---|---|
| 49zzc | 10 / 8 | 6 / 5 | 4 / 4 |
| 49zzf | 10 / 10 | 6 / 5 | 4 / 4 |
| 49zzh | 10 / 8 | 6 / 6 | 4 / 2 |
| 49zzl | 11 / 11 | 6 / 6 | 3 / 3 |

Both no-update rules scored 2/4 on the omission and return window in every cohort. The right-only rule reached the 10/11 minimum in all three strong cohorts but failed the return requirement on its own live observations. Neither benefit nor harm from including the left contribution was uniform.

[Per-pair scores](49zzm-decisions.csv) can be reconstructed from public counts with `.venv/bin/python experiments/05_learning/49zzm_decisions.py`.
