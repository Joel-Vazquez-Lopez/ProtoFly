# 49zze · Does the KC signal survive transmission?

## Plan before analysis

Reconstruct the signed trace from stored KC counts, inferred sides, actual choices and observed MN9 in 49zzc. On each pair, compute the 49zza fraction of weighted drive lost and the 49zzc spike score. This is offline inspection of the same observations. It cannot change a choice or substitute for a live run. Compare signs and sizes separately for the two layouts. Record the count of depressed edges, total depression as a fraction of baseline active drive, lower MBON total, and spike-score difference for each presentation pair. Require the fractional drive to favour the intended odour on ≥10/11 acquisition and late trials with a median advantage of ≥0.05. Call transmission to the frozen reader reliable only if it agrees with the drive winner on ≥18/22 non-initial observations. Count ties as failures.

If input is clear but the reader disagrees, screen a linear scorer that suppresses nuisance differences. Use the same 30 MBON counts and the 26 historical seeds from 49zzb. Each seed provides two paired DM1 minus DM4 count differences per condition (two layouts). Fit targets +1 for DM1 training, −1 for DM4 and 0 for baseline, weighting the baseline squared error by four. Scale features by training RMS floored at one. Use ridge penalty 10 and no intercept. Require ≥68/80 historical decisions, ≥16/20 per cell and ≥14/20 switches per layout in leave-one-seed-out predictions on the two ten-seed banks. Then freeze the all-history fit. On 49zzc require ≥10/11 intended window choices and ≥18/22 agreement with drive to advance. This screen reuses observations and is exploratory. If it fails, do not refit on the live outcomes. Test stronger modulation directly if a clear drive signal is present.

## Results

The drive signal passed. It favoured the target in all 11 window trials with median advantage 0.0804 (8.04 percentage points more depression for the intended sample). The frozen spike reader agreed with its winner on 17/22 non-initial observations, one short of the criterion. These are paired observations from two histories. A strong signal in a computed input does not establish a causal mechanism for the observed spikes.

| DM1 location | Median drive margin | Median spike margin | Agreement |
|---|---:|---:|---:|
| Left | 0.0745 | 0.4951 | 9/10 |
| Right | 0.0619 | 0.1453 | 8/12 |

Medians exclude episode 1. Positive margins favour the intended odour. The [alternative reader](49zze-model.csv) passed historical cross-validation at 77/80 (DM1 left layout 20 and 20, right layout 17 and 20, with 20 and 17 paired switches respectively). On the live records it matched the drive on 18/22 but identified the target on only 9/11 window trials. It failed the advancement rule. No live run used this alternative. The [next experiment](49zzf-gain.md) keeps the original spike reader.

Run `.venv/bin/python experiments/05_learning/49zze_transmission.py` after 49zzc. The [per-episode results](49zze-transmission.csv) include both loss fractions. The [replay arrays](49zze-replay.npz) retain counts, inferred sides, side means, summed edge weights and edge counts by KC.
