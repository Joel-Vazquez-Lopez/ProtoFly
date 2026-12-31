# A80 · Correct a turn that the body has not followed

## Plan before viewing fresh performance or running this test

Use only the A57 development histories, A72 guard and its archived baseline. A76 found that positive motor drive during a walk can still lead to yaw in the other direction. Compare two bounded changes to the steering signal sent to the gait. Do not change the stored A54 filter or A72 guard.

In a walking window preceded by two complete walking windows, with no current steering reset and absolute starting filtered turn ≥0.1, measure wrapped body yaw over those past 100 ms. Feedback boosts steering if the signed yaw in the demand direction is ≤0. The comparison boosts on every eligible window. Limit action to the same turn direction as the initial filter and preserve sign. For applied steering x, add sign(x) × 0.25 × 4|x|(1−|x|) multiplied by an envelope rising from zero over 10 ms and fading to zero over the last 10 ms of the 50 ms command. This leaves saturated commands and window endpoints unchanged. No target odour or future body information. Keep all other behaviour frozen. Audit the causal boost and its bounds from raw poses.

Require all ten A72 mechanical gates including 16/16 upright, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% each direction, ≥36/48 late turns and ≥90% A56 median speed. Require at least 118/135 correct (five more than guard), no directional count decrease from 54 left and 59 right, and at least three more correct than unconditional boost for a feedback advantage. Report A57 separately. Do not tune from the independent panel. Only run if time permits a complete comparison and report. Two low-priority workers maximum.
