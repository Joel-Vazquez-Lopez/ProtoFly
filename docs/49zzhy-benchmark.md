# 49zzhy · What does the two-odour result establish?

## Plan before analysis

Use saved 49zzhx trials only. Compare the observed next decision with a simple reference that repeats the previous chosen odour after reward or missing taste and switches after explicit negative taste. Use two analyses. First condition on the actual previous choice and sensory classification. Then run the reference alone over the schedule from each recorded first choice, presenting the same environment rule to its own choices. Verify the policy function takes only the previous choice and observed feedback. Require all 152 transitions accounted for. Report disagreements, matches and errors per history, and first follow-up and omission outcomes. Do not claim a performance advantage if the reference ties or exceeds the learner.

For the two non-opening, non-switch errors in history 6, reconstruct the full 32-term margin oriented to the designated odour. Partition into the two right MBON07 terms, other ten plastic targets, remaining 18 MBONs and two KC totals. Check the sum within 1e-7. Compare the immediately preceding stimulus and sign, layout, sampling order and contribution of each group. A group is a common score-level candidate only if its contribution is negative and omitting it leaves a strictly positive margin in both errors. No changes or causal claim. This is post hoc model interpretation.

## Results · a simple reference matches recovery

Over 152 transitions, the simulated learner was correct 134 times. The policy that repeats after reward or silence and switches after explicit negative taste was correct 136 times, both when given the actual preceding choice and when run independently from the recorded opening choice. Both policies succeeded on all 16 first follow-ups and on all 16 returns after omission. Including opening choices gives 137/160 for the learner and 139/160 for the independent reference. The reference chooses labels only and requires no simulated walk.

The only disagreements occurred in history 6. Layout and sampling order were unchanged from the preceding episode in both cases. Episode 2 followed negative taste and had a margin of −0.007335 for DM1. Episode 13 followed reward and had a margin of −0.010119 for DM4. The two right MBON07 terms favored the correct odour on both visits. The other ten plastic targets contributed −0.041148 and −0.028352. Omitting their score terms at fixed spikes yields +0.033813 and +0.018233. No other group reversed both errors. This diagnostic is conditional on the two errors and does not justify deleting any reader terms.

The task rewards rapid adjustment in a binary environment. A stronger learning test would sometimes present an identical negative taste on a still-rewarded odour and after a genuine change. This would require using earlier evidence to manage false switches. Evaluate any candidate against the same simple policy.

Run experiments/05_learning/49zzhy_benchmark.py. [Transitions](49zzhy-transitions.csv) · [By history](49zzhy-summary.csv) · [Error margins](49zzhy-errors.csv)
