# 49zzhv · Prospective missing-evidence test

## Plan before schedule generation

Use eight new histories starting with empty memory, four per odour. Within each initial odour permute first switches over episodes 5–8 and independently permute second switches over offsets +6 to +9 from the first. Withhold all taste at +2 after each switch regardless of choice. End each history at +5 after its second switch. Use timing stream 522000, balanced layout and sampling order across the four histories per initial odour at each absolute episode before truncation using 522001, and distinct seeds 522101 + 100 times history plus zero-based walk index. Check published seed columns and commit the schedule before simulation. No replacements or tuning.

Keep 49zzhr settings. Classify feedback from the frozen three-cell rule and pooled spikes across 24 receptors. A trio score >60 reinforces, other contacts with ≥1 receptor spike give the existing negative update. At a contact with neither, retain 0.6 times the prior trace and add zero evidence. Missed contacts leave the trace unchanged. No reward or event label enters this classifier. At each omission rerun the next decision at the same seed, order and layout with the old negative update from that exact omission point. Only the new policy walks onward. Verify all recorded scores, traces, paths, sensor counts, eligibility and counterfactual scores. Two low-priority workers on disjoint histories.

Require all choices reached, upright ≥0.8, no ties, perfect three-way classification and ≥20/24 acquisition. Require ≥14/16 correct immediately before switches and at each +2, +3, +4 and +5. Count an omission and immediate return as a joint success only if both are correct. Require ≥13/16 joint, ≥6/8 per initial odour and per switch number, and ≥1/2 per history. Require ≥12/16 correct at both +4 and +5. Report conditional returns on actually correct omission visits. For evidence of improvement separately require ≥4 more correct immediate returns than the old update and two-sided exact sign-swap p ≤0.05 on per-history totals. Report every miss and comparison, including +1. This is a fixed close-spacing challenge and an engineered classifier in an environment where missing taste silences the receptor panels.

## Results · passed both criteria

All 152 walks reached the chosen source. Minimum upright was 0.9048. The sensory gate classified 101 rewards, 35 negative tastes and 16 omissions correctly. Pooled receptor counts ranged from 1,115 to 1,308 on reward and 1,114 to 1,280 on negative taste, and were zero on every omission. There were no ties. All 24 acquisition walks in episodes 2–4 succeeded.

| Relative to switch | First switch | Second switch |
|---|---:|---:|
| Previous visit | 8/8 | 8/8 |
| Switch | 0/8 | 0/8 |
| +1 | 1/8 | 1/8 |
| +2, omitted | 8/8 | 8/8 |
| +3, return | 8/8 | 7/8 |
| +4 | 8/8 | 8/8 |
| +5 | 8/8 | 8/8 |

The fly reached the new source on all 16 omissions, then returned on 15/16. The old negative update gave 0/16 correct matched next decisions. The new rule gained 15 with zero losses, improving every history (exact two-sided p = 0.0078125 over eight history totals). The old control used the same incoming history and made a sniff decision only. It did not walk a parallel history. All 16 pairs at +4 and +5 were correct.

There were 117 correct choices out of 152. The 35 misses were four first visits (histories 2–5), 16 unannounced switches, 14 first follow-ups and one failed return after the second omission in history 1 episode 16 (margin −0.002415). Only history 5 after switch one and history 0 after switch two succeeded at +1. In those two cases the omission followed an earlier rewarded visit to the new source. [49zzhw](49zzhw-speed.md) tests whether the previous trace delays the response to an explicit negative taste.

This engineering result depends on silent sensory panels at omission, episode resets, scaled weights and a calibrated reader. The learner never receives a switch or omission flag. The simulation uses event labels to present taste and launch the control only.

Run experiments/05_learning/49zzhv_neutral.py for blocks 0 and 1 in the body environment, then 49zzhv_score.py. [Schedule](49zzhv-schedule.csv) · [Walks](49zzhv-walks.csv) · [Event outcomes](49zzhv-events.csv) · [Gates](49zzhv-gates.csv) · [Replay](49zzhv-replay.npz)
