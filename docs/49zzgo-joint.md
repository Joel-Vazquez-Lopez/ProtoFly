# 49zzgo · Joint right MBON07 plasticity freeze

## Plan before simulation

On all eight 49zzgj histories freeze the union of the 673 and 682 incoming KC pairs tested in 49zzgk and 49zzgm. Verify 9,433 remaining plastic pairs across ten MBONs, correct weights every episode, exact first observations, paths, scores and episode-two incoming traces, and all fork, feedback and choice checks. Keep the two-spike gate and calibrated reader including both cells. Use separate low-priority workers on even and odd blocks.

Require minimum upright ≥0.8, all 156 taste classifications correct and all chosen sources reached for interpretable learning comparisons. Apply the same acquisition ≥20/24, last stable and omission return ≥7/8, late ≥14/16 per arm, ≥12/16 triples, ≥6/8 per initial reward and ≥1 per history gates. Strong retention additionally requires ≥23/24 acquisition and ≥15/16 triples.

Compare late triples by history against each single freeze. Require ≥2 additional net losses relative to each single and lower performance in ≥2 histories per comparison for descriptive evidence that retaining either cell helps. For statistical support require two-sided paired sign-swap p ≤0.025 for both contrasts over eight histories. Report new errors where both singles were correct, first divergences and the interaction in lost triples (joint loss minus the sum of single losses). Interpret the interaction descriptively given the bounded score. Do not equate loss of plasticity with silencing a neuron. If joint performance falls, distinguish loss of learning from loss of feedback and examine matched decisions before reward histories diverge.

## Results · learning weakened, statistical criterion missed

The joint freeze left 9,433 selected pairs. Both blocks completed and the baseline checks passed. All first episodes and incoming episode-two traces matched. All 156 trajectories reached the chosen source. Minimum upright was 0.9090 and all 156 taste classifications were correct. The one-spike diagnostic would have made two errors. The model chose the designated source 104/156 times.

| Measure | 12 targets | First frozen | Second frozen | Both frozen |
|---|---:|---:|---:|---:|
| Acquisition | 24/24 | 21/24 | 24/24 | 18/24 |
| Last stable | 8/8 | 8/8 | 8/8 | 6/8 |
| Omission returns | 8/8 | 7/8 | 8/8 | 5/8 |
| Late move / omit / stay | 16 / 16 / 16 | 12 / 13 / 12 | 16 / 14 / 16 | 11 / 11 / 9 |
| Joint late triples | 16/16 | 8/16 | 14/16 | 5/16 |

Both retention and behavioral gates failed. Late triples split 2/8 for initial DM1 and 3/8 for initial DM4. Ten late choices were wrong where both single freezes were correct. The joint freeze lost three additional triples versus the first (three worse histories, none better, p = 0.25), and nine versus the second (six worse, one better, p = 0.0625). Both descriptive criteria passed. Neither met the 0.025 statistical criterion. Eleven joint losses minus eight and two individual losses leaves one excess loss on a bounded scale. This evidence does not establish compensation.

Seven histories first changed in the prefix. Three changed at episode two despite identical incoming memories. History 7 first changed after branching. See [49zzgp](49zzgp-early.md) for early comparisons.

Use both 49zzgj blocks with `--two-spike-events --freeze-leader --freeze-peer` and no other mask flag. Score with 49zzgo_joint.py. [Trials](49zzgo-results.csv) · [Paths](49zzgo-paths.csv) · [Replay](49zzgo-replay.npz) · [Triples](49zzgo-triples.csv) · [Paired changes](49zzgo-comparison.csv) · [Histories](49zzgo-histories.csv) · [Statistics](49zzgo-summary.csv)
