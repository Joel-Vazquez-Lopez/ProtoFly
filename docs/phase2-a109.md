# A109 · Do held actuator targets or ongoing balance corrections sustain drift?

## Plan before analysis and simulation

Use A108's neutral N0 and previously steered H0soft histories on all 16 development recordings. Retain all 135 original turns. For the 129 with ≥100 ms walking, begin interventions immediately after the first 50 ms of walking, when all new steering is zero. Within each history restore identical physical state, gait clock, contacts and controller history before every branch. Replay the prefix unchanged. Only the original history advances between turns.

Cross two changes in a four-arm comparison.

* Native keeps the existing hold and balance corrections.
* Retarget replaces the last commanded joint angles during each subsequent pause with the 42 measured leg angles at pause onset. Ease to that fixed target over 5 ms, then back to the original target over the last 5 ms before walking or the branch end. No change to adhesion or walking commands. This diagnostic uses known pause boundaries and tests the held **target value**, not removal of all joint stiffness.
* Suppress omits the swing-foot balance offsets during subsequent walking, including pending and newly triggered corrections. Keep the underlying gait and adhesion intact.
* Both applies both changes. Without a subsequent pause the corresponding two arms are identical by construction and may reuse trajectories.

Record native target differences between histories at each hold, actual retarget magnitudes, emitted corrections, minimum up and peak target steps. Check every sham against A107 poses, controls, 1 ms up and post-window yaw within 1e−7. Require exact restoration, equal prefixes including positions and velocities, unchanged walking and gait timing, identical steering at the gait boundary, no applied corrections when suppressed, and no hold effect without pauses. Stop interpretation for mismatches. Two low-priority workers maximum.

## Pass criteria

Use rightward yaw in radians from the intervention boundary through the end, pauses included. For each turn and arm take H minus N. Compute effects as reductions in this gap. Average the two hold contrasts over balance settings and the two balance contrasts over hold settings. Verify their sum equals the joint reduction. Report both histories separately, simple effects, interaction (hold effect with feedback minus hold effect without), joint reduction, and the remaining gap. Use all eligible turns for general effects and separately report the pause subset for hold and turns with native nonzero corrections in either history for balance.

Require median ≥0.05 rad, positive medians on both cue sides and in ≥75% of ≥12 histories to support a recurring contribution. Apply symmetric thresholds for a negative effect. Require agreement in the relevant exposed subset for either individual mechanism. A subset with fewer than 12 histories or missing a side is inconclusive. Require a positive passing individual effect and the paired difference in its favour passing the same all-turn thresholds for dominance. Report 95% percentile intervals from 10,000 resamples of whole histories, seed 709000. Require all compared arms upright (minimum up ≥0.8), and median peak target step on exposed turns ≤1.25 times native in each history type for the corresponding intervention. Report instability and withhold affected attributions if these checks fail. No controller changes, cue-driven intervention or independent validation claims.
