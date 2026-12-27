# 49zzi · Can three MBONs retain the choice signal?

## Plan before viewing 49zzh outcomes

The same three right MBONs led the spike margin changes for both 49zzc and 49zzf. Test a reduced score on the fresh 49zzh observations. Freeze roots 720575940628783363 and 720575940623381956 (MBON07), plus 720575940617552340 (MBON02). Compare the original coefficients restricted to these three, the negative unweighted sum of these three, and all right MBONs with original coefficients. No intercept or rescaling. Report all three, and the full reader for comparison. No changes to the live controller. Ties are failures.

For each reduced rule require ≥10/11 acquisition and late correct choices with ≥4 per target, all four omission and return choices, ≥18/22 agreement with the full reader after episode 1, and ≥25 percentage points over the same reduced rule on no-update recordings in the 11-trial window. Report both odour directions and both spatial layouts. These predictions are conditional on what the actual controller experienced. A successful alternative still needs its own fresh live test. No rule will be substituted for 49zzh. Withhold advancement if no reduced rule qualifies.

## Results

Only the right-only reader qualified for [fresh live testing](49zzl-right.md). Every rule scored 6/11 on its no-update recordings. No learning score tied.

| Reader | Window | DM1 / DM4 | DM1 left / right | Empty and return | Agrees with full |
|---|---:|---|---|---:|---:|
| Weighted trio | 10/11 | 4/5 and 6/6 | 4/4 and 6/7 | 3/4 | 18/22 |
| Negative sum of trio | 10/11 | 4/5 and 6/6 | 4/4 and 6/7 | 3/4 | 18/22 |
| Right only | 10/11 | 4/5 and 6/6 | 4/4 and 6/7 | 4/4 | 18/22 |
| Full | 8/11 | 2/5 and 6/6 | 3/4 and 5/7 | 2/4 | 22/22 |

The alternatives only rescored [observations from the original reader](49zzi-sparse.csv). Run `.venv/bin/python experiments/05_learning/49zzi_sparse.py` after 49zzh.
