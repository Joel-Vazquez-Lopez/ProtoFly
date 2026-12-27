# 49zzv · Can a historical side offset protect both odours?

## Plan before calibration or analysis

The 49zzt selected DM1 observations favour the target on the left. To test a side correction without using reward, estimate the mean right-reader score separately by perceived side from the three unique no-update cohorts 49zzc, 49zzh and 49zzl, 72 samples total. Exclude 49zzf because it duplicates the first cohort. Use the existing inferred-side bit from receptor activity. No true location, intended reward, odour, outcome or live training data enter the fit. Subtract the corresponding historical mean from each sample's frozen right-reader score. Ties fail. As a calibration check, require leave-one-cohort-out RMS of paired baseline margins to decrease when pooled, with no cohort worsening more than 10%.

Use every 49zzp observation for evaluation, with the original 42 scored observations as in 49zzq. Require ≥40/42 correct, ≥19 correct for each intended odour if there are at least 19 observations for that odour (otherwise require all), both missed returns corrected, all previously correct returns retained and ≥7/8 late pairs including at least one per history. Report all changed decisions, acquisition and pre-switch counts. Also evaluate the ten selected 49zzt traces including all four combinations, requiring ≥36/40 and no losses among the 20 matched-success combinations. No tuning on evaluation outcomes. This is exploratory since the choice of test followed the observed spatial imbalance. Even a successful rule needs a prospective trial.

## Results

**Rejected.** No-update mean scores were −1.8668 on the perceived left and −2.0169 on the right. Pooled held-out RMS fell from 0.461 to 0.448. The three bank changes were 0.392 to 0.386, 0.567 to 0.530 and 0.403 to 0.416. The calibration criterion passed.

On the 42 scored observations the adjusted score fell from 37 to 36 correct. It reached 18/23 DM1 and 18/19 DM4. The adjusted score picked 12/12 in acquisition, 2/4 on the empty episode, 3/4 on return and 3/4 just before the switch. Across the 26 scored pre-switch observations it gave 21 correct. Late pairs fell to 7/8 (2, 1, 2, 2 by history). In the crossed test it picked 33/40 and retained 19/20 matched successes. It did not qualify for live testing.

| History | Changed decisions on recorded observations |
|---|---|
| 1 | Lost episode 5 and moving-branch episode 11 |
| 2 | Gained moving-branch episode 9 and lost episode 10 |
| 3 | Gained episodes 4 and 6 |
| 4 | Lost episode 5 |

Two changes occurred at S+1 outside the 42 scored observations. Replaying a different choice does not recalculate later neural input or movement. The known target never enters the correction, and the original live results stand.

Run `.venv/bin/python experiments/05_learning/49zzv_side.py` with the archived no-update runs, 49zzq and 49zzt. [Calibration arrays](49zzv-calibration.npz) · [All original and adjusted decisions](49zzv-results.csv) · [Crossed observations](49zzv-cross.csv).
