# A108 · Does rightward drift travel with motion or with the configuration left behind?

## Plan before analysis and simulation

Use A107's smooth removal pair, N0 (neutral history) and H0soft (previously steered with the 10 ms transition). Replay the same 16 development histories. Retain all 135 original turns and use all 129 with ≥100 ms of walking for reciprocal swaps. Intervene at two matched times.

* **After transition, primary.** Exchange motion immediately after the first 50 ms of walking. All subsequent steering is zero in both arms. This isolates what maintains rotation once the command is gone.
* **At reversal, sensitivity.** Exchange motion before the first window, even if stopped. Keep each recipient's normal transition. This tests whether early motion has already changed posture by the primary checkpoint.

In each direction replace all generalized velocities, including joint rates, local free-root angular velocity and world translation rotated into the recipient heading. Preserve vertical velocity from the donor. Keep positions, contact geometry, control state, prior targets, balance corrections, adhesion and gait clock with the recipient. Never carry an intervention into another turn. Use each original replay as its own sham. A configuration effect here includes all retained nonvelocity state, not just joint angles. No default changes. At most two low-priority workers.

## Checks and pass criteria

Require equal walking schedules and gait time at each exchange, exact checkpoint restoration, unchanged recipient positions, identity of transferred rates within 1e−7, matching steering inputs, and sham poses, controls and 1 ms up matching A107 within 1e−7. Check the original history between branches. Verify post-window heading against A107. Stop interpretation for mismatches. Require up ≥0.8 for all compared turns.

Measure gross ground impulse as the sum of contact force magnitudes integrated over the first 5 ms after each intervention, normalized by weight × 5 ms. Include adhesion-related contact reactions. Flag an exchange if gross impulse exceeds twice the larger paired sham or twice weight × 5 ms, whichever is larger, or peak gross force exceeds three times the larger paired sham peak or three body weights, whichever is larger. Report both directions. Require ≥90% unflagged pairs at each timing and repeat the decision on pairs unflagged in both directions. Withhold attribution if the clean comparison disagrees, either cue is absent or fewer than 12 histories remain.

Score rightward thorax yaw from the end of the first walking window to the reversal end, pauses included. Label cells by recipient configuration then velocity source. Per turn estimate motion as ((NH−NN)+(HH−HN))/2 and configuration as ((HN−NN)+(HH−NH))/2. Check their sum equals HH−NN. Report simple effects, interaction HH−HN−NH+NN, paired configuration minus motion, and medians with 95% percentile intervals from 10,000 whole-history resamples (seed 708000).

For a recurring contribution require ≥0.05 rad median, positive medians on both cue sides and in ≥75% of histories. Use symmetric thresholds for negative effects and interaction. Call one source larger only if both its positive contribution and the paired difference in its favour pass on all and clean pairs. Require agreement at both timings for a general conclusion. Otherwise distinguish the two timings. No claim about learned behaviour or fresh validation.
