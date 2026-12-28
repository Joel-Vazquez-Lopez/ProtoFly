# 49zzgg · Live restriction to the 12 targets of PAM12 and PAM11

## Plan before simulation

Rerun the eight 49zzcs histories with the same schedule, seeds, empty memories, three branches, two-spike CB0573 feedback, calibrated proxy, body settings and resets. Apply the existing learned multiplier only to KC edges ending at the 12 MBONs reached by the first two 49zzgb roots. All other KC edges retain their scaled baseline. The mask is hand-set and static. No PAM spikes trigger learning. This is a matched intervention with prior knowledge of the baseline. A passing result requires independent replication and a live complementary control before claiming specificity.

Verify all 15,535 pairs and baseline weights, exact selected versus unselected multipliers every episode, and first-episode observations, MBONs, decisions and body paths against the original archives. Require all 49zzcs integrity checks and original gates: minimum upright ≥0.8, all 156 taste classifications correct including all forks, ≥20/24 acquisition, ≥7/8 final stable and ≥7/8 omission returns, ≥14/16 late per arm, ≥12/16 jointly correct late triples with ≥6/8 per initial reward and ≥1 per history. Separately require ≥15/16 late triples and no more than one lost acquisition choice against 49zzcs for retention. Report the first divergent decision, contact and taste errors. If retention fails, locate the first change in KC counts, MBON terms and score before considering a different mask. Do not tune on individual failures.

Use two low-priority workers on disjoint even and odd histories. Save each completed history atomically and reuse completed files only after checking the mask. No change to production defaults.

## Results · passed matched live retention

All eight histories completed. Both workers verified the 15,535 plastic pairs and the selected 10,788 ending at 12 MBONs. The other 4,747 retained their scaled baseline. The first episode of every history matched the original observations, decisions, neural readouts and physical path. All 148 later trials changed both KC and MBON samples, starting at history 0 episode 2 with changes in 310 KCs and ten MBONs. The second-minus-first score changed from −0.083907 to −0.074719 there. No choice or source contact diverged in any of the 156 trials.

| Offset from hidden event | Move | Omit once | Stay | All three |
|---|---:|---:|---:|---:|
| 0 | 0/8 | 8/8 | 8/8 | 0/8 |
| +1 | 0/8 | 8/8 | 8/8 | 0/8 |
| +2 | 8/8 | 8/8 | 8/8 | 8/8 |
| +3 | 8/8 | 8/8 | 8/8 | 8/8 |

Acquisition was 24/24, last stable choices 8/8, omission returns 8/8 and late triples 16/16 (8/8 per initial reward). Five initial choices and the first two choices after all eight reversals were wrong, so 135/156 contacts were at the designated source. All 156 trajectories reached the chosen source. Minimum upright was 0.909. The two-spike gate classified 156/156 contacts correctly. The old one-spike rule would have falsely detected sugar at the move fork in history 5, episode 8, with one late spike on each side. This comparison uses the recorded path only.

The restriction preserved behavior under the hand-set CB0573 update and calibrated spike reader. It does not show that the silent PAM pair taught the fly, that this subset is uniquely necessary or that the result generalizes. The complementary 18-target control and independent histories are next. No default was changed.

## Reproduction

Run from the repository root with the archived 49zzcs baselines available. The two blocks may run concurrently. Score after all eight archives exist.

```sh
export PYTHONPATH=src MPLCONFIGDIR=$PWD/results/mpl49zzem
nice -n 8 .venv-body/bin/python -u experiments/05_learning/49zv_taste.py --block 0 --two-spike-events --restricted-targets
nice -n 8 .venv-body/bin/python -u experiments/05_learning/49zv_taste.py --block 1 --two-spike-events --restricted-targets
.venv/bin/python experiments/05_learning/49zzgg_live.py
.venv/bin/python experiments/05_learning/49zzgg_compare.py
```

[Trials](49zzgg-results.csv) · [Paths](49zzgg-paths.csv) · [Neural replay](49zzgg-replay.npz) · [Triples](49zzgg-triples.csv) · [Paired changes](49zzgg-comparison.csv)
