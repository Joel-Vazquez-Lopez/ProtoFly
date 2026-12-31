# A75 · Holdout test of restart and pause coordination

## Plan before fresh recordings

Use the A74 fresh panel exactly once with the following fixed choice. Compare A66 original mechanics and A56 walking against A71 walking plus the A72 guard. If the guard loses any A72 upright history, use the A68 50 ms restart ramp on every restart with A71 walking instead. This fallback is set before completion of A72 because the A68 ramp kept 16/16 upright. Either way record the final selection before examining A74. Freeze every threshold. Neither controller sees the scoring schedule. Both use identical recorded brain input and independent resets. Run in complete seed pairs, at most two low-priority workers. No claims on partial panels.

Primary pass requires all 16 upright at 1 ms, ≥15/16 each upright pauses, physical recoveries, strong advances, correct initial turns and timely command sequences, ≥87.5% pooled correct reversals, ≥85% mean per-history reversal accuracy, ≥80% each direction, ≥36/48 late turns, ≥12/16 full passes, ≥90% of concurrent original median speed and no fewer correct reversals than concurrent original. Retain every loss. Report mechanical gates separately, using the same ten A61 measures with the pooled threshold scaled to 110/135 of available reversals and the concurrent original speed as reference. No new defaults. Failure analysis is descriptive only and does not reopen the holdout for tuning.

Verify seeds, resets, command recurrence, phase, controller interpolation, first balance losses and paired cue counts. Compare both conditions on the same strong epochs and report gains and losses. A paired difference interval uses 10,000 bootstrap resamples of histories, seed 675000, taking 2.5th and 97.5th percentiles of mean history accuracy difference. The resampling unit is the recording. The same underlying connectome, schedule distribution and pairing pool limit generalization.

## Selection before fresh data

A72 guard reached 16/16 upright. The primary condition is therefore A71 walking plus the selective guard. Do not use the fallback. Compare to A66 original. This decision was locked before the first A74 run.

## Result

**Failed.** All 32 replays finished. The candidate passed 10/14 primary and 8/10 mechanical criteria. Original passed 8/14 and 7/10. Both stayed upright 16/16, advanced 16/16, recovered 15/16, started in the correct direction 15/16 and made 40/48 late turns. Upright pauses and timely command sequences each improved from 12/16 to 16/16. Median speed went from 10.318 to 10.336 mm/s. Neither condition passed a full history.

Both achieved 105/133 reversals (78.95%), 56/68 left and 49/65 right. The mean per history was 78.36%. There were zero sign gains or losses. The paired mean difference and both bootstrap limits were zero because every pair tied. This does not establish equivalence beyond these recordings. Both missed recovery on 674007. History 674016 had every reversal right but missed the initial direction. No original falls occurred, leaving fall prevention unresolved on new histories.

[Criteria](phase2-a75-gates.csv) · [Histories](phase2-a75-histories.csv) · [Epochs](phase2-a75-epochs.csv) · [Paired differences](phase2-a75-paired.csv) · [Bootstrap](phase2-a75-summary.csv) · [Restart data](phase2-a75-restarts.csv) · [Windows](phase2-a75-windows.csv) · [Original](phase2-a75-original.npz) · [Candidate](phase2-a75-guard.npz)

![Paired pause and steering outcomes](phase2-a75-comparison.png)
