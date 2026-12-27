# 49zzo · Would the same flies have switched anyway?

## Plan before simulation

Through episode 9 both 49zzl histories had already chosen the future target before the scheduled switch. Test the causal effect of moving sugar on later choices with a paired no-switch branch. Keep sugar on the initial odour throughout except the same episode 5 omission. Reconstruct the identical signed trace from stored observed KC counts, inferred sides, actual choices and MN9 through the episode preceding the scheduled switch. Start new brain and body episodes from the normal reset. Reuse 49zzl seeds and the frozen right-only reader, gain 4× and threshold 30. Run episodes 8–12 and 9–12 respectively. The unchanged prefixes can be shared because neither branch knows future assignments and only the trace persists across resets.

Demand identical counts, scores, first contact, pose path and timing on the branch episode before any new taste. If this fails, discard the fork and use full no-switch runs. Require correct classification of the different outcomes at both branch points, ≥8/9 correct taste classifications, minimum upright ≥0.8, and path and score reconstruction as before. On the five late pairs (switch + 2 onward), require both branches to reach their respective intended odours on ≥4/5 paired seeds including at least two successes in each direction. Report post-switch pairs and all late contacts. The switch episode can never count as a reward-driven divergence. This is a paired causal check conditional on two selected histories. It cannot rescue the original omission failure or establish generality.

## Reproduction

Run after 49zzl. The saved arrays retain the shared prefix for path verification. Published branch tables contain only the nine newly simulated episodes. In those tables unprefixed fields refer to keeping sugar in place and switch fields refer to the original 49zzl episodes. Offset zero is the first opportunity to taste a different outcome.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --spikes --strong --fresh --right-only --stay
done
.venv/bin/python "$D/49zzo_stay.py"
.venv/bin/python "$D/49zzo_plot.py"
```

[Paired records](49zzo-results.csv) · [Branch observations](49zzo-counts.csv) · [Branch trajectories](49zzo-traces.csv) · [Original experiment](49zzl-right.md)

## Results

**The paired test passed at 4/5 late pairs.** At both branch points, the two runs had identical initial KC counts, 30 MBON counts, scores, physical trajectories, first contact and timing. The new taste observations differed. Keeping sugar on the original odour yielded 10 and 17 MN9 spikes on the empty alternative, while moving it there yielded 79 and 74. All nine no-switch taste outcomes were classified correctly at 30. The minimum paired upright score was 0.909. The shared-prefix reconstruction passed and no full rerun was needed.

![Actual contacts when sugar stayed versus moved](49zzo-contacts.png)

With DM1 initially rewarded, both flies reached their respective target on episode 9. On episode 10 both went to DM4, an error in the no-switch branch. Both followed their own rewards on episodes 11 and 12. With DM4 initially rewarded, both reached DM4 on episode 10, an error in the switched branch. Episodes 11 and 12 were correct in both branches. Late paired success was 2/3 and 2/2. Across all post-branch pairs it was 5/7.

Changing the reward location changed later behaviour in these two histories. The first contact in each pair preceded the change in observed taste, so it cannot count as learned reversal. Neither this result nor the 11/11 window in 49zzl resolves premature switching, reliability after omission, or generalisation. The controller still uses a calibrated readout, separate samples, engineered memory and hand-set steering. These nine new episodes share the original histories and do not provide nine independent replications.
