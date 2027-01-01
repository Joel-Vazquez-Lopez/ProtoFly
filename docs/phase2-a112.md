# A112 · Can front-foot adjustments last until contact without losing balance?

## Plan and pass criteria before simulation or analysis

Repeat A111 on the same 16 development histories. Retain all 135 original turns and score the same 129 eligible paired turns. Use the same unchanged reference and four 0.03 mm lateral requests, joint offsets, caps and 10 ms onset ramp. Restore identical checkpoints within N (neutral) and H (previously steered), starting after the first 50 ms of walking with no further steering. Use at most two low-priority workers. No change to the default controller.

Replace only the fixed release schedule. On each targeted front foot independently, starting at walking age 40 ms, latch the first **completed** 1 ms bin containing a tarsal ground contact. Begin a cubic 10 ms release on the next walking tick. If no contact arrives by 100 ms of walking, start release then, reaching zero by 110 ms. Pauses freeze the offset and its walking clock but can latch contact. Retain truncated attempts. Use the same rule on both legs with no future contact, cue, or outcome information. As in A111 the experimental onset and sham Jacobians are diagnostic inputs.

### Checks and outcomes

Verify exact physical restoration, unchanged prefix, walking, phase and steering, matching A111 plans and sham traces within 1e−7, and all A111 force and moment checks. Independently reconstruct every release from the archived contact bins. Require full amplitude through the triggering bin, no early release, and zero after the taper when observed. Report timeouts, truncated attempts and releases during pauses. Stop interpretation for validation failures.

Measure late swing at walking ages 45–49 ms. Compare actual lateral position with sham at each branch's first contact from age 40 through 99 ms, including pauses. Apply this same window to A111 fixed releases. Keep missing contacts in the coverage denominator. Require ≥75% coverage, median intended late-swing displacement ≥0.005 mm and median intended contact displacement ≥0.005 mm for each leg and history type. For improved left delivery require a positive median paired contact displacement gain over A111 in N and H on common contacts. Report right-side changes too.

Retain A111 safety criteria in each history type (all up ≥0.8, median minimum-up loss ≤0.01, median peak target step ≤1.25× sham, median path and support ratios ≥0.95). For drift require ≥0.05 rad median paired reduction in the H minus N yaw gap versus sham, positive medians on both cue sides and gait phases and ≥12/16 histories, and a positive lower bound of a 98.75% whole-history percentile interval (10,000 resamples, seed 712000). Require median H yaw reduction ≥0.05 rad, lower median absolute H yaw and median absolute N yaw at most 0.02 rad above sham. Require positive median paired drift improvement versus the corresponding fixed release as well as delivery and safety to claim benefit.

Keep the A111 torque test (≥0.01 body weight × mm median reduction in excess front rightward moment over the first 100 walking ms or available prefix, ≥12 positive history medians and positive median reduction in the lateral-force term). Report later yaw. No mechanistic claim without a passing benefit. These are local interventions, not a continuous policy or independent validation.
