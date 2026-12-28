# 49zzcc · Does differential KC drive reach right MBONs?

## Plan before analysis

Use 49zzcb's matrix and both sets of 72 observed KC pairs with the original trace. Separately for left and right targets compute fractional loss using reference weights as in 49zza, then absolute remaining drive (weighted KC spike counts) and actual MBON spike counts. Define target advantage as greater fractional loss, lower remaining drive or fewer spikes on the target. For every cell with both drive denominators positive report each sign. Reconcile pooled reference and remaining totals across sides against 49zzcb. No interpretation of lower spikes as a native preference rule.

On each sampling condition's unaffected wrong choices with all three 49zzcb margins positive, identify the first failing stage on the right, in order of fractional loss, absolute remaining drive, pooled spikes and learned spike score. Count ties as failures. Require a strict majority at the same stage in both conditions for a shared diagnosis. Report left counts and correct choices, and identify any right cells with all three advantages on ≥75% of these errors in both conditions. No reader change. If relative efficacy is preserved, evaluate its information value on other frozen histories before proposing a separate engineered positive control.

## Results

No selected error failed first at fractional drive on either side. **No single right-side stage accounted for a majority under both conditions.** For original sampling, five of nine first failed at pooled spikes. With symmetric sampling, four of five first failed at absolute drive. The left side first failed at absolute drive on six of nine and four of five respectively. No right cell had all three advantages on at least 75% of errors in both conditions.

| Condition and side | Errors, first failure counts | Correct choices, first failure counts |
|---|---:|---:|
| Original left | 0 / 6 / 2 / 1 | 1 / 5 / 34 / 21 |
| Original right | 0 / 3 / 5 / 1 | 0 / 1 / 12 / 48 |
| Symmetric left | 0 / 4 / 0 / 1 | 0 / 8 / 22 / 36 |
| Symmetric right | 0 / 4 / 1 / 0 | 0 / 4 / 8 / 54 |

Columns within each group are fractional loss, absolute drive, pooled spikes and all three positive. The final category on errors implies a failure of the weighted right spike score. All pooled totals reconciled. Low pooled firing is not necessary for a correct weighted choice. Test the reference-based calculation as a [separate control](49zzcd-efficacy.md).

[Pooled](49zzcc-pooled.csv) · [Per cell](49zzcc-cells.csv). Run `.venv/bin/python experiments/05_learning/49zzcc_right.py`.
