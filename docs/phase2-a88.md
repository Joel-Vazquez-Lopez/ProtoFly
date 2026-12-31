# A88 · Scheduled phase changes from the fly's own sensory evidence

## Plan before controller implementation and runs

A86 removed 28 induced balance losses and recovered four original errors, but the reverse phase change did not reproduce those errors. A87 found both directions sometimes benefited from a transition. Test whether a smooth phase change helps during continuous walking histories when the controller has no access to the cue boundaries or requested side.

Use A81 motor memory on all 16 A57 recordings. Detect the first two consecutive clear receptor samples on the same side (total normalized activity ≥1 and absolute contrast ≥0.4). The first confirmed side initializes memory. On each later confirmed change, permit a single A86 transition in the confirmation window or either of the next two windows if A81 commands walking. Cancel pending changes immediately on absent, ambiguous or contradictory input. Keep the last confirmed side. No forced steps, no history-specific tuning, no clock linked to trials. The 50 ms blend uses the previous schedule for the starting joint trajectory and the new schedule for grip and corrections. Keep the new phase through stops and later turns until another confirmed switch. Walking, steering and the A72 guard stay fixed. Report every switch. Compare with the archived A81 trajectories, verifying the unchanged prefix and scheduled adhesion, walking and steering throughout.

Require 16/16 upright, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial directions, ≥118/135 reversals, ≥55/67 left and ≥60/68 right, ≥41/48 late turns, ≥4 full physical histories, ≥90% A81 median speed and ≥98 sustained turns by A82. Report gains and losses and all A57 criteria separately. This is a development test. Retain every outcome. No defaults change. Do not apply to the previously examined A74 panel.

## Result

**Failed, six of twelve criteria met.** All 101 schedule switches were reproduced independently from the antenna and walking traces. Scheduled adhesion matched at 1 ms and walking and filtered steering matched A81. All 16 stayed upright, paused, advanced and recovered. Fifteen had correct initial turns and fifteen had timely command sequences. No change was made to the defaults.

| Development outcome | A81 memory | A88 continuous |
|---|---:|---:|
| Left | 55/67 | 57/67 |
| Right | 60/68 | 54/68 |
| Correct | 115/135 | 111/135 |
| Sustained | 98/135 | 88/135 |
| Late | 41/48 | 40/48 |
| Full physical histories | 4/16 | 3/16 |
| Median speed, mm/s | 10.058 | 8.674 |

There were six gains and four losses on the left. On the right six were lost with no gains. The A57 right, pooled, mean and full criteria failed. Median speed reached 86.23% of A81. Frequent smooth changes preserved balance at a cost to movement and steering.

[Switches](phase2-a88-events.csv) · [Paired turns](phase2-a88-paired.csv) · [Histories](phase2-a88-histories.csv) · [Criteria](phase2-a88-gates.csv) · [A57](phase2-a88-historical.csv) · [Body](phase2-a88-body.npz)
