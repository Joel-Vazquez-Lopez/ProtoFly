# A113 · Does extra front-leg torque come from sideways force or its lever arm?

## Plan before analysis and simulation

Replay the unchanged A110 neutral (N) and previously steered (H) histories. Retain all 135 original turns and score the same 129 eligible pairs after the first 50 ms of walking, when steering is zero. Keep pauses. A110's millisecond averages do not identify individual contact locations, so record each front leg at every 0.1 ms physics tick. No perturbation, controller change or independent validation claim. Two low-priority workers maximum.

In the level heading frame let x be the fore–aft contact position from the whole-fly centre of mass and F the signed sideways force (left positive, in body weights). Rightward moment is −xF in body weight × mm. Use actual tarsal ground contact for stance. Sum over contacts on each front leg separately. Compute the net force F, exact moment M and representative x weighted by absolute lateral force (unweighted mean if all zero). Retain the within-foot residual R = M + xF. Repeat with the unweighted contact centroid to test sensitivity. Never divide by net force. Separate non-tarsal contacts.

On ticks when the same foot is grounded in both replays, split H minus N exactly into:

* force change at the mean location, −(F_H−F_N)(x_H+x_N)/2
* location change at the mean force, −(x_H−x_N)(F_H+F_N)/2
* residual change, R_H−R_N

When only one replay has contact assign the entire difference to unmatched stance. When neither has contact assign zero. Do not invent a location for an absent foot. Sum legs and divide by all scored ticks to express contributions to the original mean moment. Also report shared-stance-only means per foot, contact coverage, unilateral contributions, walking versus pause and first 50 ms versus remainder. Report the other yaw terms and the middle and hind pairs from A110 for context.

## Checks and pass criteria

Require matching poses, controls, 1 ms up, zero post-checkpoint steering, gait time, contact fractions, front lateral forces and lateral moments versus A110 within 1e−7. Require all upright (up ≥0.8), A110 sampled force and root wrench checks, finite values and exact moment reconstruction to 1e−9. Stop interpretation for mismatches.

For force, location, unmatched contact, residual and force minus location, report median contributions per turn with 95% percentile intervals from 10,000 whole-history resamples (seed 713000). A recurring rightward contribution requires median ≥0.01 body weight × mm, positive medians on both cue sides and both starting tripod phases, positive medians in ≥12/16 histories and positive lower interval bound. Use symmetric criteria for opposing effects. Require a positive passing force or location contribution and a passing paired advantage over the other in both centroid definitions to call it larger. Require the total front lateral moment excess to pass too. If unmatched contact or residual also passes, report it explicitly.

To link a leading term to the size of the drift require Spearman correlation ≥0.30 with the H minus N yaw gap, positive within each side and phase and ≥12 histories, in both definitions. Report all correlations. An exact accounting of torque does not establish a causal effect on thorax yaw. A failed gate stays failed. No fitting or tuning.
