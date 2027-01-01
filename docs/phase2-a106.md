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
