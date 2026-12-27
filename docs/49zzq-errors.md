# 49zzq · Where does randomized approach fail?

## Conditional plan before analysis

Run only if any behavioural criterion in 49zzp fails. Only initial exposure logs from the first two histories have been inspected at planning. Keep separate the 26 pre-switch observations after first exposure and the 16 late branch observations (S+2 and S+3 for both arms). Include omission and return in the pre-switch set. Report every observation including initial exposures, S and S+1 outside the error totals.

Reconstruct the signed KC trace from centered observations, recorded choices and actual MN9 after contact. Copy the pre-switch trace into each branch. Compute the 49zzj fractional drive margin at 4× and the frozen right spike margin, both oriented toward the scheduled target. Also replay the 49zzn uncertain update and a diagnostic perfect taste label derived from actual delivery. Neither counterfactual changes recorded actions or counts.

Classify a wrong contact by the following order. If the fly did not reach its choice, count a movement failure. Otherwise a positive drive margin but wrong spike choice is a reader disagreement. For nonpositive drive, a positive perfect-taste replay indicates a taste-sensitive trace. The remainder are unresolved trace errors. Ties in drive do not count as positive. Report categories per period. Call a category dominant only with strictly more than half of all scored errors across the two periods and at least three examples. Also report transmission agreement among all 42 scored observations and the paired late drive winners. The input proxy is an engineering diagnostic and has no access to the decision code.

If reader disagreements dominate, assess repeatability at fixed trace with independent neural draws. If unresolved trace errors dominate, test short versus accumulated memory offline. If taste dominates, stress-test the uncertainty rule. No post hoc substitution for 49zzp.

## Reproduction

The 2/4 return result activated this analysis. The old 49zzj replay file supplies a static vector of summed connection strengths for the 5,068 connected KCs in model order. Neither that vector nor the delivery-label comparison enters a live decision. Use the actual registered order of prefix, moving branch and unchanged branch. Reset the replay at the first episode of each history.

```sh
.venv/bin/python experiments/05_learning/49zzq_errors.py
```

[All recorded outcomes and diagnostic margins](49zzq-errors.csv) use positive values for evidence toward the intended odour. The perfect-taste replay only changes a trace after an actual contact. The uncertain rule leaves memory untouched for 17–29 spikes. Both use the same observed counts and choices even after their first disagreement with the original trace.

## Results

**Reader disagreement dominated.** The fly reached the intended patch on 21/26 scored pre-switch and 16/16 late branch trials. In all five misses the body reached the chosen patch and the fractional drive favoured the target. All involved DM1. There were no movement failures, taste-sensitive errors or unresolved trace errors by the specified classification. Agreement between the spike choice and the drive winner was 37/42.

| History | Episode | Drive advantage | Spike margin |
|---|---:|---:|---:|
| 1 | 6 | +0.031 | −0.071 |
| 1 | 9 | +0.095 | −0.381 |
| 3 | 4 | +0.057 | −0.013 |
| 3 | 6 | +0.058 | −0.102 |
| 3 | 7 | +0.066 | −0.246 |

The original and perfect-taste replays favoured the intended patch on 42/42 scored observations. Ignoring uncertain taste gave 41/42. It skipped a legitimate non-sugar response of 21 spikes in history 3, removing the only update before episode 2. All three reached 8/8 late paired drive winners. The marginal benefit of skipping uncertain outcomes seen earlier did not repeat here. No alternative controlled a live choice.

The fractional drive uses reference strengths unavailable to the spike reader. Disagreement identifies a failure between this input proxy and the decision. It does not show that the learned synapses alone were sufficient for biological navigation. [49zzr](49zzr-repeat.md) tests fixed-state repeatability.
