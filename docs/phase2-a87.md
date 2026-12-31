# A87 · Does the turn follow the schedule or the movement history?

## Plan before viewing A86 scores

Use the four outcomes per A86 epoch from the two histories and two scheduled phases. Each row represents a different physical history. The columns assign the A81 or A83 phase, including the first 50 ms blend on the off-diagonal. Pool no repeated turns as independent animals. Confirm the original schedules differ by an odd multiple of half a cycle and the intervention makes the assigned phases agree modulo a cycle. Analyze all 43 reversals and flag unstable rows.

For the nine A84 changed signs (six losses, three gains), label a turn phase-consistent if both switched outcomes follow the other native sign. Label it history-consistent if both keep their own native sign. Label remaining cases mixed or unstable. Repeat with a 0.05 rad margin, requiring all four absolute angles to reach that magnitude. Require ≥6/9 stable matches for a predominant pattern and ≥5/9 with the margin to call it robust. Report left and right separately and retain every outcome.

As a secondary measure on all 43 cases compute the mean signed yaw difference between assigned phases within each turn, averaging over both starting histories. Compute the matching history contrast averaged across both phases. Orient both as A83 minus A81. Report median absolute magnitudes on stable turns and counts with a larger absolute history contrast. These contrasts include the transition dynamics. A history difference can include prior steering interpolation, contact and momentum. Without another intervention it cannot attribute the difference to any one component.

## Result

**Neither phase nor history reached the predominance threshold.** All 43 comparisons were stable. The single phase-consistent turn was an original gain. Of the six original losses, four were mixed and two followed history. No original loss consistently followed phase.

| Changed signs | Phase | History | Mixed |
|---|---:|---:|---:|
| Left (7) | 1 | 1 | 5 |
| Right (2) | 0 | 1 | 1 |
| Total (9) | 1 | 2 | 6 |
| With all four magnitudes ≥0.05 rad | 1 | 1 | 6 |

Across 43 turns the median absolute phase contrast was 0.132 rad and the history contrast was 0.188 rad. History had the larger magnitude in 26/43 turns, including 14/28 left and 12/15 right. Left medians were 0.200 and 0.207 rad for phase and history. Right medians were 0.093 and 0.165 rad. These paired differences include the transition path and carryover in body motion. They do not identify a single neural or mechanical cause.

![All changed turns, separated by starting history](phase2-a87-comparison.png)

In the [full table](phase2-a87-crossed.csv) the first letter identifies the starting history and the second the assigned schedule. A denotes A81 and B denotes A83. Angles are positive toward the cue. A mixed case changes sign in only one starting history. [Analysis](../experiments/06_autonomy/phase_history.py)
