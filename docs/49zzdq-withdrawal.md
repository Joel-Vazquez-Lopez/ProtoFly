# 49zzdq · Does pre-contact activity persist after odour drive stops?

## Plan before recording

Repeat the same 16 unique approaches from 49zzdn in two paired conditions. At contact use the existing subtype setup with LB3c panel selected and taste rates zero in both arms. Continue the usual odour input in one arm and set DM1, DM4 and shared olfactory Poisson rates to zero in the other. Keep receptors, refractory settings, brain, trace, body pose and random seed unchanged. Run for 1 s at the contact pose without updating learning. This is a passive withdrawal test within the existing diagnostic circuit.

Verify the original approaches, exact final 500 ms pre-contact event identity against 49zzdn, equal contact poses, zero taste rates, nonzero olfactory rates only for continuation, and no new olfactory Poisson drive requested in withdrawal. Record all spikes locally. Compare the four leading sources, eight active PAM targets, both detectors, all olfactory target roots and the 2,262-member 49zzdp component. Publish counts for ten 100 ms bins plus the pre-contact baseline.

For each leading source require continuation to maintain ≥50% of pre-contact count in the final 500 ms on ≥7/8 histories and ≥3/4 per initial reward per cohort. Require the same gate on withdrawal for persistence. Call odour dependence if continuation passes but withdrawal falls below half of paired continuation in ≥7/8 and ≥3/4 per initial reward in both cohorts. Report actual ratios, partial responses and time courses. If all four persist, test whether ongoing activation depends on the circuit's hand-set receptor refractory periods. If all collapse, distinguish shared and odour-specific drive. Do not equate one second of persistence with indefinite activity.

## Results

All 32 approaches matched the recorded pre-contact streams and paired poses. All four leading sources maintained at least half their baseline spikes in 8/8 histories per cohort during both continuation and withdrawal. No individual source fell below half of paired continuation. Combined withdrawal counts in the final 500 ms retained 91.2% and 88.8% of baseline. Across all withdrawal trials the 1,497 stimulated olfactory targets produced 118 spikes in the first 100 ms and none thereafter.

| Group | bp before / on / off | bs before / on / off |
|---|---:|---:|
| Right SMP177 | 538 / 527 / 516 | 530 / 523 / 507 |
| Left SMP177 | 468 / 471 / 394 | 471 / 469 / 372 |
| Right CRE011 | 582 / 598 / 593 | 598 / 583 / 595 |
| Left CRE011 | 436 / 429 / 342 | 428 / 432 / 325 |
| Active PAM targets | 338 / 314 / 340 | 325 / 314 / 318 |
| CB0573 pair | 0 / 0 / 0 | 0 / 0 / 0 |
| Recurrent component | 413441 / 399585 / 281763 | 409433 / 404133 / 280561 |

Counts sum over eight histories per cohort in equal half-second windows. The withdrawal test supports persistence over the tested second. It does not show indefinite activity, reward memory or dopamine release. The next control should restore native receptor refractory periods at withdrawal and compare against the original off arm.

Run block zero with `--subtype LB3c --odour-drive on` and repeat with `off`. Repeat both with `--subtype-replication`. Score via `PYTHONPATH=src .venv/bin/python experiments/05_learning/49zzdq_withdrawal.py`. [Controls](49zzdq-controls.csv) · [Bins](49zzdq-bins.csv) · [Summary](49zzdq-summary.csv)
