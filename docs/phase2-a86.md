# A86 · Smooth the phase transition

## Plan before simulation

A85 introduced a joint command jump greater than 1.35 rad. Repeat every A85 fork, holding all other inputs fixed. For the first 50 ms of actual walking only, blend the native joint trajectory into the phase-shifted trajectory at the same steering demand using smoothstep from 0 to 1. The scheduled adhesion and swing-correction rules remain exactly as in A85. Their timing follows the shifted phase throughout. Hold through stopped windows. Compare with the abrupt shift and native continuation at identical states. Use every reversal even if it ends during the transition. Report how many have a full subsequent walking window.

Require exact A85 checkpoint and native trajectory matches, peak first walking tick under 0.01 rad for every shifted branch, peak single-tick joint command change under 0.10 rad throughout and zero balance losses for a clean contrast. Keep all five A85 phase criteria, including ≤3 losses among the 33 retained. Report all directions and stability separately. Only call the abrupt transition a contributor to instability if at least half the 28 A85 balance losses disappear with no more than two new ones. This intervention changes the transition trajectory and cannot identify the effect of a steady phase alone. No default changes or cue timing in a deployable controller.
