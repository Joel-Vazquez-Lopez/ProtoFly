# A85 · Same physical state, opposite gait phase

## Plan before simulation

Use all 43 A84 opposite-phase reversals, including the six losses and three gains. Each had an odd number of earlier extra steps and no extra step during this reversal. Replay both prior histories (A81 and A83) from reset. At each reversal make an in-memory copy of the complete MuJoCo data and controller state. Compare native continuation with a half-cycle shift only in the scheduled joint, adhesion and swing-correction phases. Keep elapsed time, ongoing corrections, steering, walking, contact state and body pose unchanged at branching. Apply the shift through that reversal only. Restore the checkpoint for native continuation. This deliberately abrupt intervention uses scoring boundaries for diagnosis. It is not a proposed controller.

Verify equal integration state, contacts, prior commands and controller state at the fork, identical walking and motor inputs through each pair and agreement of native poses and 1 ms up with both archived histories within 1e−7. Stop interpretation on mismatch. Record orientation, joint-command jumps, ground contacts, signed yaw and scheduled gait. Require up ≥0.8 throughout for a stable turn. Report raw signs, signed endpoint yaw ≥0.05 rad separately, and every new loss. A missed balance threshold never counts as rescue. Analyze left and right separately.

Primary test on the six A84 losses requires at least four stable rescues when shifting A83 back, at least four wrong signs induced by shifting A81 forward, and at least three losses showing both effects. Require no new falls and no more than three losses among the other 33 originally correct turns retained by A83 when shifting A83 back. Report both full sets of 43, including gains outside the six, without exclusions. A change to a different phase can itself produce a discontinuous first command. Report peak first-walking-tick joint differences and investigate a smoother contrast separately if that is a concern. Treat this as a conditional, selected development comparison. No fresh validation or controller promotion.

## Result

**Failed all five criteria.** All 86 native continuations matched their archives. Switching phase back rescued zero of six losses. Switching forward caused two wrong signs on those six, with zero reciprocal cases. Eleven of 33 retained turns failed after shifting A83. Across 86 interventions 28 crossed the balance threshold, 27 during left turns. The first walking tick changed a joint target by 1.356–1.362 rad against 0.00272 rad in the native arms. This test exposes a large command discontinuity. It cannot establish that the normal phase difference caused the original losses.

| History and side | Native correct | Shifted raw correct | Shifted ≥0.05 rad | Balance losses | Stable gains | Correct turns lost including instability |
|---|---:|---:|---:|---:|---:|---:|
| A81 left | 25 | 16 | 15 | 16 | 0 | 15 |
| A81 right | 14 | 14 | 13 | 0 | 0 | 0 |
| A83 left | 24 | 14 | 14 | 11 | 0 | 12 |
| A83 right | 12 | 10 | 9 | 1 | 0 | 2 |

The shift used the same gait clock with π added to the offsets for joint and adhesion scheduling and swapped the swing correction tripod. All checkpoints restored exactly. Native pose, control and orientation matched through the final tested turn in each history. The data include 13 distinct recordings and repeated comparisons within them.

[All turns](phase2-a85-turns.csv) · [Six losses](phase2-a85-reciprocal.csv) · [Criteria](phase2-a85-gates.csv) · [Checkpoints and trajectories](phase2-a85-forks.npz)
