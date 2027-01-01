# A110 · Which leg asymmetries accompany persistent rightward drift?

## Plan before simulation and analysis

Replay A109's unchanged N0 (neutral) and H0soft (previously steered) branches for all 135 turns on the same 16 development recordings. Compare the 129 turns with ≥100 ms walking from the end of their first 50 ms of walking, when the steering input is zero. Keep pauses. No perturbation or tuning. At most two low-priority workers.

Record the seven actuated angles of each leg and distal tarsus position at the checkpoint and every 1 ms thereafter. Measure forward, outward and vertical tip position relative to the thorax in a level heading frame and straight-line distance from coxa to tip. At every 0.1 ms physics tick measure tarsal ground contact presence, per-leg forward, outward and vertical ground reaction and rightward moment about the whole-fly centre of mass. Separate the forward-force, lateral-force and contact-couple terms. Accumulate in 1 ms bins. Gross vertical reactions include adhesion-related loads.

Require sham poses, controls, 1 ms up and post-window yaw within 1e−7 of A109, matched gait times, walking flags and zero steering after the checkpoint. Require all upright (up ≥0.8), finite data and matching leg and joint identities. Verify forces against FlyGym at 50 ms boundaries to 1e−7 absolute or 1e−8 relative. Require integrated absolute ground moment discrepancy versus the root constraint wrench ≤1% of gross absolute leg moment, including non-leg ground contacts in the check. Stop interpretation on mismatch.

## Pass criteria

For front, middle and hind pairs, mirror right yaw and roll, keep pitch, and take left minus mirrored right. For rightward torque sum the two signed leg moments. Contrast H minus N within the same turn. Report all six legs, checkpoint geometry, first 50 ms averages, remaining averages and whole-period averages. Report how many turns have a later period. Positive yaw means right.

Screen the 7 joint, 4 geometry, contact fraction, 3 force and total moment features per pair. Require a whole-period absolute median difference ≥0.02 rad, 0.02 mm, 0.05 contact fraction, 0.05 body weights or 0.02 body weight × mm respectively. Require matching sign in both cue sides, both starting tripod phases, early and later pooled medians and ≥12/16 history medians. To track the size of drift also require Spearman correlation with the paired rightward yaw gap ≥0.30 after orienting by median sign, positive within each side and each phase, and positive in ≥12 histories. Zero variance is uninformative. Report checkpoint associations with later yaw for geometry and angles separately. Use ranks with average ties.

Test the 48 whole-period correlations together by a two-sided maximum absolute correlation reference from 10,000 random whole-history sign flips of the centred yaw ranks (seed 710000). Require adjusted p ≤0.05 for a lead. Treat this as a clustered diagnostic under a sign-symmetry assumption. Call a pair a linked mechanical candidate only if it has both a passing joint or placement measure and a passing force or rightward moment measure with positive excess rightward moment. Contact alone cannot qualify. If none pass, report partial patterns without declaring a cause. Simultaneous associations cannot establish causation or a feedback rule.
