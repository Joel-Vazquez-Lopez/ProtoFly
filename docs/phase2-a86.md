# A86 · Smooth the phase transition

## Plan before simulation

A85 introduced a joint command jump greater than 1.35 rad. Repeat every A85 fork, holding all other inputs fixed. For the first 50 ms of actual walking only, blend the native joint trajectory into the phase-shifted trajectory at the same steering demand using smoothstep from 0 to 1. The scheduled adhesion and swing-correction rules remain exactly as in A85. Their timing follows the shifted phase throughout. Hold through stopped windows. Compare with the abrupt shift and native continuation at identical states. Use every reversal even if it ends during the transition. Report how many have a full subsequent walking window.

Require exact A85 checkpoint and native trajectory matches, peak first walking tick under 0.01 rad for every shifted branch, peak single-tick joint command change under 0.10 rad throughout and zero balance losses for a clean contrast. Keep all five A85 phase criteria, including ≤3 losses among the 33 retained. Report all directions and stability separately. Only call the abrupt transition a contributor to instability if at least half the 28 A85 balance losses disappear with no more than two new ones. This intervention changes the transition trajectory and cannot identify the effect of a steady phase alone. No default changes or cue timing in a deployable controller.

## Result

**Clean transition passed. Reciprocal phase test failed.** Every checkpoint and native trajectory matched A85. All 86 branches included at least one full walking window after blending. Peak first-tick displacement fell to 0.00274 rad or less and the largest single-tick change anywhere was 0.08057 rad. All 28 induced balance losses disappeared with zero new ones. Minimum up was 0.838. The abrupt command transition contributed to instability under these test conditions.

| Starting history | Native left | Shifted left | Native right | Shifted right | Shifted ≥0.05 rad, left / right |
|---|---:|---:|---:|---:|---:|
| A81 | 25/28 | 28/28 | 14/15 | 14/15 | 28 / 12 |
| A83 | 24/28 | 26/28 | 12/15 | 13/15 | 26 / 12 |

Shifting A83 rescued four of the six losses, three left and one right. All 33 previously retained correct turns survived. One of the three original gains was lost (657014, reversal 1). Shifting A81 caused zero of the six errors, so no case passed in both directions. It instead gained three left turns. The intervention can improve a turn without proving why the original error occurred.

[Turns](phase2-a86-turns.csv) · [Reciprocal outcomes](phase2-a86-reciprocal.csv) · [Criteria](phase2-a86-gates.csv) · [Transition checks](phase2-a86-checks.csv) · [Paired balance](phase2-a86-transition.csv) · [Archive](phase2-a86-forks.npz)
