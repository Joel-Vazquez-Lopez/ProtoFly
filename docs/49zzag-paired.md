# 49zzag · Fit the decision the reader actually makes

## Plan before calibration

The live reader uses a single-sample ridge model trained on six historical seeds, then discards left coefficients. Compare one alternative trained directly on simultaneous differences between the two recorded sample vectors (sequential sniffs). Use the same 15 right MBONs. Train exclusively on 49zzp, using episodes 2 through 6 and offsets +2 and +3 on both branches. Exclude first encounters, fork and ambiguous early changes. Include all errors. Fit first minus second count vectors to +1 if the first target is correct and −1 otherwise. Impose order symmetry with no intercept, scale each column by its RMS floored at 1 and use a fixed ridge penalty 10. Only spike counts are available to the scoring function. Freeze weights before evaluation.

This is exploratory because 49zzw outcomes informed the question. On 49zzw require at least 18/20 per odour in episodes 2–6, 7/8 returns, at least 14/16 late paired successes and at least one per history. On the recorded-rule states in 49zzaf require no decrease in correct decisions for each context and each intended odour and at least two net gains overall. Ties fail. Both sets of gates must pass for a new physical pilot. Do not mix with the retention intervention. These are replay decisions with the old controller's histories. Reject a failing reader without retuning on the evaluation data.

## Results

**Reject the paired reader.** The [frozen model](49zzag-model.csv) improved late comparisons but lost early choices. Training used 36 historical decisions. The new draws used only recorded-rule states.

| Decision set | Original | Paired fit |
|---|---:|---:|
| 49zzw early DM1 | 18/20 | 16/20 |
| 49zzw early DM4 | 20/20 | 18/20 |
| 49zzw returns | 7/8 | 6/8 |
| 49zzw late pairs | 13/16 | 15/16 |
| Histories with a late success | 7/8 | 8/8 |
| Fresh return DM1 / DM4 | 7/8 · 8/8 | 6/8 · 8/8 |
| Fresh move DM1 / DM4 | 3/8 · 7/8 | 5/8 · 7/8 |

The fresh net gain of one missed the required two. DM1 return accuracy fell. A new choice would have altered future memory, so the late counts apply only to replay. [Balanced scores](49zzag-balanced.csv) · [Fresh scores](49zzag-fresh.csv).

Reproduce with the public arrays from 49zzp, 49zzw and 49zzaf. Use `.venv/bin/python experiments/05_learning/49zzag_paired.py --fit` to rebuild coefficients. Omit the flag for evaluation.
