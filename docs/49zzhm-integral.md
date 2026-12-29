# 49zzhm · Is reward separable in the unscaled input to CB0631?

## Plan before analysis

Use the original signed synapse counts and all arrivals with voltage effect inside the contact. Primary feature is the summed weighted count from the two CB0573 and right CB0542 inputs identified by 49zzhc. Compare with the entire signed input, all positive inputs and the same three inputs' passive peak. No altered weights. For each scalar freeze the maximum control value among co A and B only and classify strictly above it. Commit the thresholds before scoring other contacts. Verify against 49zzhd. This is an engineered diagnostic based on previously examined histories, including selection of the trio.

Require ≥7/8 detections with ≥3/4 per initial reward on every panel and cohort in 49zzhd, and in each bp/bs original and reseeded run in 49zzhe. Require zero false alarms. Report calibration separately, all errors, smallest margin and first threshold crossing time for the monotone primary feature. If it passes, test removal of each of the three contributions under the same calibration protocol before considering a new prospective test. If it fails, distinguish threshold transfer from overlapping classes. No claim of endogenous PAM activity.

## Results · the weighted count separated the archived contacts

The 16 co subset controls set the strict threshold at 60. All 16 co subset reward contacts exceeded it. Across the other 144 contacts the rule detected 64/64 rewards and rejected 80/80 controls. Across all 176 contacts the smallest reward value was 115, the largest control was 60 and two controls tied the threshold. Reward latency was 77.7–502.3 ms with median 139.55 ms.

| Input measure | Reward detections out of 80 | False alarms out of 96 |
|---|---:|---:|
| Three weighted counts | 80 | 0 |
| Whole signed count | 30 | 20 |
| All positive counts | 53 | 29 |
| Three-input passive peak | 80 | 15 |

The trio was identified using some of these recordings. The rule selects sources and counts arrivals externally. It does not show that CB0631 or PAM fired. [49zzhn](49zzhn-removals.md) checks the source subsets.

Run experiments/05_learning/49zzhm_integral.py using the [locked thresholds](49zzhm-lock.csv). The optional `--freeze` reproduces the calibration. [Trials](49zzhm-trials.csv) · [Groups](49zzhm-summary.csv)
