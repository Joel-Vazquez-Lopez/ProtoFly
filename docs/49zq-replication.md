# 49zq · Independent replication of the feedback controller

## Plan before collecting new data

Use exactly one additional cohort. Freeze the original 49zk readout, gait and 49zl–m assays. No retraining, seed replacement or additional cohorts based on outcomes. Generate near seeds 490701–710 and far seeds 490801–810 with baseline and both assignments. These are disjoint from all prior training, development and test sets.

Primary test is the original single-response design. Apply the 49zl prefix, 49zh neural, 49zl approach and 49zm choice gates in full. Report all outcomes even if any gate fails. Keep the earlier failed neural result visible. As a secondary check repeat the 49zo fixed three-sample rule with this cohort, first scoring its 49zh decoder criteria and then both physical assays if it qualifies. Report overlapping triplets as ten starting indices, not independent samples. Do not select among methods based on their performance. End this series after this replication and report the remaining limitations.

## Replication results · 27 December 2026

**The original single-response physical tests passed but the neural match gate failed again. The secondary three-response rule passed both neural and physical tests.** Three-response results are from a new cohort relative to 49zo. Within that cohort the ten triplets overlap. Counts are descriptive, with no independence assumption.

All initial prefix checks passed. Matched MBON activity decreased on 20/20 trials in each odour and intensity. At full strength DM1 and DM4 reductions were 51.47% and 50.75%, with zero changes for the unrewarded stimulus. At half strength the reductions were 46.70% and 40.20%. Unrewarded loss was 7.65% under DM1 reward and 0% under DM4 reward.

| Readout | Full assignment / baseline correct | Half assignment / baseline correct |
|---|---|---|
| Single side | 80/80 and 40/40 | 78/80 and 38/40 |
| Single match | 80/80 and 40/40 | 74/80 and 40/40 |
| Three side | 80/80 and 40/40 | 80/80 and 40/40 |
| Three match | 80/80 and 40/40 | 80/80 and 40/40 |

Half-strength single left DM4 gave 7/10 correct paired switches, repeating the specific 49zl failure. All other switch counts were 10/10 and all seed means rose. Single-sample errors can affect both reward assignments in the same seed.

| Test | Live | Controls |
|---|---|---|
| [Single sample, one patch](49zl-rep.csv) | 40/40 contacts | 0/40 each opposite, blind and frozen |
| [Single sample, two patches](49zm-rep.csv) | 39/40 correct, one left DM4 timeout | Blind 14 correct, 14 wrong, 12 timeouts. Frozen 40 timeouts. |
| [Three samples, one patch](49zl-rep3.csv) | 40/40 contacts | 0/40 each opposite, blind and frozen |
| [Three samples, two patches](49zm-rep3.csv) | 40/40 correct | Blind 13 correct, 13 wrong, 14 timeouts. Frozen 40 timeouts. |

Single and three-sample protocols both improved closest distance by at least 5.79 mm against opposite and blind and 5.22 mm against frozen within every stimulus to rounding. All ten seed averages improved. All live contacts followed a sensory change. Median time to correct choice was 1.35 s for both methods. Nine of ten single and ten of ten integrated starting indices switched correctly in both layouts. Minimum upright was 0.905. The two-source test used 424 distinct physical command prefixes for single and 227 for triple, so the trial count is not a count of independent physical realisations.

## Reproduction

The [single](49zq-rep-inputs.csv) and [integrated](49zq-rep3-inputs.csv) inputs and [gait](49zq-gait.csv) let the body assays run without the private local simulation files. Each row has a starting seed index, assignment (0 baseline, 1 DM1, 2 DM4), proximity, side, odour, two scores and 18 walking counts. The gait file follows the 42c parameter order. Use the existing FlyGym 2.1.1 environment for motion and the pandas environment for reports. Restore verifies existing data and never overwrites a different gait.

```sh
export PYTHONPATH=src
D=experiments/05_learning/49zq_replicate.py
for tag in rep rep3; do
  .venv/bin/python "$D" restore --tag "$tag"
  .venv-body/bin/python "$D" single --tag "$tag"
  .venv-body/bin/python "$D" choice --tag "$tag"
  .venv/bin/python "$D" report --tag "$tag"
done
```

For the full neural rerun, follow the two 49zl brain bank commands with the extra flag `--replication`, then run `PYTHONPATH=src .venv/bin/python experiments/05_learning/49zq_replicate.py prepare`. Use the same body commands. For earlier results the restore tags are dev, fresh and triple. The cached controller assumes pre-separated odour channels, quantised sensing and repeated draws. [49zr](49zr-live.md) addresses brain continuity separately.
