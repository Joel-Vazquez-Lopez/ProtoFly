# A106 · Does the fly drift right without previous steering?

## Plan before simulation and analysis

Use the A81 body, unchanged gait, adhesion, support feedback and 0.1 ms physics. Start each replay from the standard warmed neutral state. Remove steering from the beginning by zeroing all targets. Replay each of the 16 A57 development walk/stop schedules for 12 seconds. Compare to the archived A105 inherited starts, where steering faded over the first 50 ms of walking. For both, score only the same remaining time after that first walking window in the 129 reversals with ≥100 ms walking. Preserve pauses. This matches gait phase and elapsed time, while varying the entire steering history including the fade. Also report all 135 whole turns.

As a separate sufficiency test, run uninterrupted walking from neutral for 12 seconds at zero steering, starting once on each tripod. Swap both gait offsets and the support correction schedule by half a cycle. Discard the first second for scoring. Report each of the remaining eleven one-second changes, total rightward radians per second and displacement. These are deterministic controls, not independent animals.

## Validation and pass criteria

Require equal neutral starts within 1e−7, finite poses and upright samples, every actual gait steering input zero, 500 inputs per walking window and none during stops. Require exact walking matches and gait times within 1e−7 of A81 and the A105 branches, matching post-fade counts and yaw for inherited traces within 1e−7. Report minimum up sampled every ms. If any branch falls below 0.8, withhold its group's interpretation. Positive rotation means right throughout this report. Use unwrapped 50 ms thorax headings. No odour side information in gait control.

* Walking mechanics alone suffice for sustained drift if **each** uninterrupted run turns right ≥0.10 rad/s on average after settling and ≥9/11 seconds are rightward. If only one passes, report phase dependence.
* With natural pauses, require the A105 persistence thresholds from neutral, ≥0.05 rad median post-window rightward rotation on each cue side and positive within-history medians in ≥12/16 histories.
* Test the extra contribution of previous steering using paired inherited minus neutral post-window yaw. Require median ≥0.05 rad, positive medians on both sides and positive within-history medians in ≥12/16 histories. Apply the symmetric criterion to a reduction. Report a 95% percentile interval for the pooled median from 10,000 resamples of whole histories with replacement, seed 706000. Failure is inconclusive about smaller effects.

If both mechanical tests pass, previous steering is unnecessary for drift in this model. If only the scheduled test passes, investigate the walking and stopping sequence. If both fail and inherited excess passes, prioritize previous steering. Do not equate any result to a specific leg defect or biological asymmetry. No tuning or default changes. Two low-priority workers maximum.

## Results

**Previous steering made the largest measured contribution to the rightward rotation seen in A105.** The inherited-state comparison passed. Both tests of persistent drift from neutral failed. The neutral fly did turn right at startup, and some stop–start histories accumulated substantial rightward rotation.

![Uninterrupted walking and the paired effect of previous steering](phase2-a106-comparison.png)

### Uninterrupted walking

| Starting tripod | First second, rad right | Next 11 s, rad/s right | Rightward seconds | Net displacement over scored 11 s | Minimum up |
|---|---:|---:|---:|---:|---:|
| Original | 0.353 | 0.0111 | 6/11 | 223.76 mm | 0.895 |
| Opposite | 0.332 | 0.0187 | 5/11 | 223.70 mm | 0.873 |

The first second contributed about 20° and 19° rightward. Both runs changed rotational direction repeatedly after settling. Neither met the 0.10 rad/s or 9/11 consistency criterion. These two controls retain support feedback and the simulated body and ground. They test the combined walking system.

### Matched walking and pause schedules

The 129 qualifying turns cover the same intervals as [A105](phase2-a105.md), starting after the first 50 ms of walking. Positive angles point right regardless of cue. The final column is the median of paired differences.

| Cue | Turns | Neutral, rad | Inherited, rad | Extra after previous steering, rad |
|---|---:|---:|---:|---:|
| Left | 64 | 0.0040 | 0.2892 | +0.2502 |
| Right | 65 | 0.0339 | 0.1542 | +0.1135 |
| Pooled | 129 | 0.0248 | 0.2099 | +0.1800 |

The paired median was **+10.3°** (95% whole-history bootstrap interval +6.9° to +12.5°). Fifteen histories had positive median differences. Seed 657014 was the exception at −0.0185 rad. From neutral only 8/16 had positive post-window medians, and both cue groups fell below 0.05 rad. Across all 135 whole turns, including the first walking window and six turns with little or no walking, neutral versus inherited medians were 0.0024 versus 0.2816 rad for left cues and 0.0287 versus 0.1826 rad for right cues.

The full 12-second matched replays all ended to the right of their starting heading. Three accumulated over 2 rad (657011, 657012, 657014). Full trajectories include startup and periods outside the scored turns. Residual mechanical drift remains worth investigating.

### Interpretation and checks

All 18 new replays passed the start, input and timing checks. Minimum up was 0.873 across new runs and 0.834 across inherited branches. All stayed above 0.8. The neutral histories had zero steering at every walking tick. Walking flags and gait times matched the reference schedules. Archived A105 turn angles and post-fade counts reproduced.

A106 varies prior steering and the 50 ms fade together. It cannot say whether the important state was acquired before the reversal or during that last fraction of a stride. The next test should vary pre-reversal history and the first walking window separately at matched gait phase, controlling for abrupt joint changes. No controller updates or claims about fresh odour navigation follow from these development replays.

[All 135 pairs](phase2-a106-turns.csv) · [Histories](phase2-a106-histories.csv) · [Sides](phase2-a106-sides.csv) · [Interval](phase2-a106-interval.csv) · [Criteria](phase2-a106-gates.csv) · [Controls](phase2-a106-controls.csv) · [Seconds](phase2-a106-seconds.csv) · [Validation](phase2-a106-validation.csv) · [Body archive](phase2-a106-body.npz)

### Reproduction

From the repository root with PYTHONPATH=src, run [neutral_drift.py](../experiments/06_autonomy/neutral_drift.py) in the body environment for seeds 657001 through 657016. The first two seeds also launch the deterministic controls. In the analysis environment run [neutral_drift_report.py](../experiments/06_autonomy/neutral_drift_report.py) followed by [neutral_drift_figure.py](../experiments/06_autonomy/neutral_drift_figure.py). Run pytest on [neutral_drift_checks.py](../experiments/06_autonomy/neutral_drift_checks.py) to verify the committed archive without rerunning physics.
