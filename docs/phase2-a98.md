# A98 · Do matched front-leg adjustments change steering?

## Plan before simulation

A96 identified right-front posture as a lead. A97 did not establish specificity. Use all 135 strong reversals in all 16 A57 recordings under the unchanged A81 walking and motor-memory rule. Each turn starts from the original trajectory. From identical checkpoints run a zero adjustment and four perturbations, left or right front, each in both directions. No cumulative changes. Retain even turns without walking as zero-exposure controls.

During the first walking window in the reversal, add a 50 ms sin² pulse to that leg's seven actuator targets along the existing mirrored stride vector. Normalize to 0.02 rad peak Euclidean norm per leg. Use both signs equally, no side or error information in the waveform. The diagnostic uses scoring boundaries to place the pulse. No gait reset, state teleportation, grip change or suppression of normal feedback. Verify equal mirrored magnitudes and signs, same integration state, contacts, prior commands and walking and steering inputs. Require sham poses, controls and 1 ms up to match A81 within 1e−7. Stop interpretation on mismatch.

Measure signed yaw toward the cue over the full reversal, first 50 ms of walking, minimum up, sign gains and losses and all six legs' tarsal contacts and vertical ground forces at 1 ms. During the pulse report manipulated-leg change versus sham in mean absolute vertical reaction difference in body weights and number of milliseconds with changed tarsal contact presence. Report first-sample contact status and split response by that status. Raw contact reactions include effects of adhesion. Do not equate them to net support.

## Pass criteria

Use exposed turns for sensitivity. Per turn and leg average the two absolute endpoint yaw changes versus sham. A right-front specificity signal requires the right median ≥1.5 times the left, median paired right-minus-left ≥0.005 rad, positive median paired differences in ≥12/16 recordings and on both cue sides, and no new balance losses (up below 0.8). Report the 95% percentile interval for the median paired difference from 10,000 resamples of whole histories with replacement, seed 698000. Report separately whether either leg gives stable ≥0.05 rad changes under at least one sign on ≥20% of exposed turns across ≥8 recordings without any new balance losses for that leg.

For each fixed leg and sign require ≥3 net correct reversals versus A81 across all 135, neither direction worse and no new instability for a steering benefit. Never choose a different sign per turn. Record all individual gains and losses. This is a local perturbation test on development histories, not a deployable policy or an independent validation. No default changes. Two low-priority workers maximum.
