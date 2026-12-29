# A02 · Does activity persist when walking drive ends?

## Plan before simulation

Keep the A01 intact brain, trained body and empty world. Repeat seed 620101 and use a second seed 620102. Provide the same BPN input for 5 simulated seconds and change only its rate to zero for the next 55. Never reset at withdrawal. Run two low-priority workers. Verify the first 100 windows at seed 620101 match A01 on input counts, spikes, commands and pose within 1e-7. Require the A01 integrity checks and no input pulses after withdrawal. Report the first and last post-drive active windows, total and motor spikes, walking duration, displacement, and activity in the final ten seconds for each seed.

Classify persistence only if there are spikes in each of the last ten one-second bins on both seeds. Sustained walking requires a qualifying bout during the final ten seconds on both seeds using A01 criteria. Report any transient and any residual physical movement after the walking command stops. Separate brain activity, motor commands and physics. If activity dies out, inspect the resting equations before proposing a mechanism for intrinsic activity.

For A01 and both repeats also quantify net heading rotations from unwrapped yaw, per-side DNa02 counts and the sign of their difference in the common first five seconds. Flag a repeated steering bias if all distinct seeds turn at least one full rotation in the same direction with corresponding DNa02 imbalance. This is a diagnostic on two seeds, with no bias correction or model tuning.

## Results

The shared prefix reproduced A01. Both histories passed persistence and sustained walking. No stimulus pulses arrived in the 55 s after withdrawal. The first and last active windows ended at 5.05 and 60 s on both seeds.

| Seed | Post-drive spikes | Walk time | Path | Displacement | Final 10 s spikes | Final 10 s qualifying bouts |
|---|---:|---:|---:|---:|---:|---:|
| 620101 | 5,010,094 | 50.80 s | 571.25 mm | 10.18 mm | 910,786 | 5 |
| 620102 | 5,021,224 | 50.45 s | 577.46 mm | 13.03 mm | 910,569 | 4 |

Walking became intermittent, with 37 and 41 commanded bouts across the full minute, of which 30 and 25 qualified. Both ended walking, so there is no terminal interval for measuring passive drift. First-five-second turns were 1.63 and 1.51 left with left DNa02 excesses of 406 and 450 spikes. Full-minute net turns were 18.35 and 18.14 left. Both met the bias criterion. Persistence after stimulation leaves spontaneous onset unexplained.

[Window summaries](phase2-a02-summary.csv) · [Transition and motor counts](phase2-a02-transition.csv) · [Steering controls](phase2-a03.md)
