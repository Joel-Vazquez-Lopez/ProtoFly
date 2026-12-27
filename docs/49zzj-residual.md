# 49zzj · Can sensory calibration remove the initial preference?

## Plan before analysis

49zzh has already missed twice during DM1 acquisition. Assess whether a calibration learned solely on historical baseline recordings can account for fluctuations unrelated to the updates. The first four episodes of each fresh learning arm were visible when choosing this analysis. All 49zzh analyses here are exploratory.

Use the 104 baseline samples in 49za, 49zl far and 49zq far (26 seeds × two sides × two odours). Regress the original linear MBON score on the 5,068 raw connected KC counts. Include a constant, centre inputs and output, divide inputs by the root mean squared Euclidean norm of the centred rows and use ridge penalty 0.1. Repeat for negative total spikes. No rewards or history labels, inferred sides or actual synaptic strengths enter these regressions. For each new sample subtract the fitted score from the measured score. This explicitly adds a learned sensory reference and KC activity to the choice. It is an engineering diagnostic distinct from spike-only MBON choice.

Require improvement of ≥15% in RMS paired baseline margin over each uncorrected rule across the 24 unique 49zzc and 49zzh no-update trials combined, without an increase in either seed bank. For both stronger histories (49zzf and 49zzh, assessed separately) require ≥10/11 acquisition and late correct choices with ≥4 per odour, all four omission and return choices, and ≥25 percentage points over the same corrected score on the corresponding control observations. Ties fail. Report both rules including any failures. No changes to the running trials or refitting after evaluation. Do not advance a failing rule. If neither calibration nor reduced readers pass, target repeated independent sensory measurements.

### Additional diagnostic before replay

Both 49zzh histories missed episode 6. Reconstruct the fractional input loss as in 49zze using the actual 4× multiplier and each arm's own signed history. For both cohorts report the 11-window drive winners, all four omission/return winners and drive agreement with the live reader on 22 non-initial observations. Require ≥10/11 window, all four omission/return and median window margin ≥0.05 for a clear drive signal. Evaluate the 18/22 transmission threshold separately. This diagnostic uses original strengths offline and is excluded from all controller comparisons.

## Results

Neither corrected rule qualified. Combined baseline RMS fell from 0.466 to 0.282 for the ridge score and from 30.52 to 9.23 for total counts. Both improved separately in both banks (ridge 0.340 to 0.169 and 0.564 to 0.361, total 25.78 to 7.23 and 34.62 to 10.88). Less baseline variability did not ensure adequate performance after an omission.

| Cohort and score | Window raw → adjusted | Adjusted DM1 / DM4 | Adjusted control | Empty and return raw → adjusted |
|---|---|---|---:|---|
| First, ridge | 10 → 11 | 5 and 6 | 5 | 4 → 3 |
| First, total | 9 → 10 | 4 and 6 | 6 | 4 → 3 |
| Fresh, ridge | 8 → 8 | 3 and 5 | 6 | 2 → 2 |
| Fresh, total | 9 → 7 | 3 and 4 | 5 | 3 → 3 |

The reconstructed drive passed both cohorts. Window winners were 11/11 and 10/11 with median margins 0.0834 and 0.0867. All four omission and return margins were positive in each cohort. In the fresh returns the margins were +0.0512 and +0.0436 while both spike choices were wrong. Agreement between the drive and full reader fell from 20/22 (pass) to 16/22 (fail). In the DM4-first fresh history the last margin was negative following the taste error. See the [sensitivity replay](49zzk-taste.md).

Run `.venv/bin/python experiments/05_learning/49zzj_residual.py` after 49zzh. [Per-trial margins](49zzj-margins.csv) · [Calibration inputs and fit](49zzj-fit.npz) · [First cohort replay](49zzj-49zzf.npz) · [Fresh replay](49zzj-49zzh.npz).
