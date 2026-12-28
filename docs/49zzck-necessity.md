# 49zzck · How many updates change the choice?

## Plan before running

All eight 49zzcj move branches missed twice and then succeeded twice. Test whether the change in the learned trace after the second miss was necessary for the third choice, or whether the sensory samples for that choice were sufficient even with earlier memory. This is a matched neural decision test using the existing seeds, without new walking or contact.

Run the frozen proxy on the exact +2 move sample of each history with four pre-choice traces. Use the fork trace (zero new updates), the +1 trace (first miss only), 0.6 times the +1 trace (second decay without new evidence), and the actual +2 trace (both updates). Reset fast state as before. Change no other parameter. Require exact replay of both recorded samples, MBON diagnostics and choices for the actual trace, all scores reconstructed within 1e-7, and all eight cases for each condition. Report ties, target margins and correctness per history and initial reward.

Call new evidence from the second miss necessary across these matched decisions only if the actual trace succeeds 8/8 and each alternative succeeds at most 1/8 with at least three losses per initial reward and no ties. If decay alone succeeds on two or more, distinguish passive forgetting from new evidence. If one update already works on two or more, report sample dependence. This does not measure walking or prove necessity on new histories. If the gate passes, locate where the score changes among MBON and KC contributions before proposing a faster update.

## Results

Passed. Both updates gave 8/8 correct. Fork memory, the first update alone and the first update with additional decay each gave 0/8, split 0/4 for each initial reward. There were no ties. All eight actual traces reproduced their recorded samples and decisions. The weakest positive margin with both updates was +0.04356. The closest decay-only case was −0.00636. New evidence from the second miss was necessary for these eight matched choices.

Run both blocks as in [49zzch](49zzch-live.md) using `--memory-control`, then run `.venv/bin/python experiments/05_learning/49zzck_memory.py`. The control deliberately reuses 49zzcj seeds. The seed audit now checks earlier schedules during replay and checks all existing files at initial freeze, so subsequent matched controls do not invalidate the original schedule.

[Choices and margins](49zzck-results.csv) · [Replay](49zzck-replay.npz) · [Attribution](49zzcl-contributions.md)
