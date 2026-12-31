# A104 · Does steering help even when the fly misses?

## Plan before simulation and analysis

Use the 135 A103 reversals from all 16 development histories. From each identical A81 checkpoint, replace the scalar passed to gait.action_step with zero throughout the turn. Restore and run the original, continuing only on the original trajectory. Keep walking, steering filter, timing, gait phase progression and feedback rules intact. Removing steering can introduce an abrupt change at onset. Measure maximum actuator target jumps and treat results as the local total effect of removal, including transients. Scoring boundaries select branches only. No policy change. Two low-priority workers maximum.

Verify checkpoint state, contacts and controller restoration exactly, original poses, controls and 1 ms up against A81 within 1e−7, both arms' walking, gait phase and internal steering endpoints equal, original yaw against A103 and no-walk trajectories identical within 1e−7. Require original turns 115/135. Flag up below 0.8, retain all turns. No mechanistic conclusion for groups with instability.

## Pass criteria

Use signed yaw change original minus zero, positive when steering helped. In the eight A103 opposed left misses, call steering helpful but insufficient if ≥6 gain ≥0.05 rad across ≥5 histories, with median gain ≥0.05. Call it counterproductive under the symmetric negative criterion. For the seven right misses with nonpositive delivery require ≥5 losses ≥0.05 across ≥4 histories and median ≤−0.05 for active interference. For a directional tendency without new steering require median raw rightward rotation ≥0.05 rad separately under each cue side and positive rightward median in ≥12 histories, no unstable turns. Report correct counts, gains, losses and signed yaw differences by side and original outcome, and exposure to abrupt changes. These are isolated branches with inherited state, not continuous straight walking or fresh validation.
