# 49zzk · What did the weak taste response change?

## Plan before analysis

The 49zzh DM4-first switch produced 25 MN9 spikes on a rewarded contact at episode 11, followed by a wrong choice on 12 and a negative reconstructed drive margin. This motivates a retrospective sensitivity check. No change to a completed experiment or active controller.

Choose a candidate threshold using only 49zv, 49zx and 49zza contacts. Use the smallest integer strictly above the maximum MN9 count observed without sugar in these three historical runs. 49zv has no omission. Exclude timeouts. Tabulate false positives and false negatives at this threshold and 30 on every cohort including 49zzc, 49zzf and 49zzh. Require no new false positives in any of the latter three and at least one fewer false negative there. Treat shared seeds and repeated contacts as dependent. These outcomes have been seen and cannot validate a new threshold prospectively.

Replay the fresh signed trace changing only the threshold, holding choices, KC counts and contacts fixed. Require the DM4-first episode 12 fractional drive margin to become positive from negative and no reduction in the number of positive margins in the main 11 trials. Report any changed upstream classifications and margins. This calculation cannot predict the resulting MBON spikes or physical path. Any threshold change requires future live validation.

## Results

The maximum historical no-sugar response was 16. The resulting candidate of 17 passed this retrospective check. At 30 there was one false negative each in 49zx, 49zza and 49zzh, and none in 49zv, 49zzc or 49zzf. At 17 all six recorded cohorts had zero false negatives. Neither threshold gave a false positive. This covers 136 recorded contacts, with shared seeds across arms.

Only the fresh DM4-first episode 11 classification changed in 49zzh. The next drive margin rose from −0.0724 to +0.0896 with the revised classification, taking the positive window margins from 10/11 to 11/11. This does not resolve the earlier acquisition or return errors. [49zzl](49zzl-right.md) retains the live threshold of 30 and prospectively scores both thresholds.

[Error counts](49zzk-errors.csv) · [Fixed-observation margins](49zzk-margins.csv). Run `.venv/bin/python experiments/05_learning/49zzk_taste.py` after 49zzj.
