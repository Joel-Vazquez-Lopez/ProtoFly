# A112 · Can front-foot adjustments last until contact without losing balance?

## Plan and pass criteria before simulation or analysis

Repeat A111 on the same 16 development histories. Retain all 135 original turns and score the same 129 eligible paired turns. Use the same unchanged reference and four 0.03 mm lateral requests, joint offsets, caps and 10 ms onset ramp. Restore identical checkpoints within N (neutral) and H (previously steered), starting after the first 50 ms of walking with no further steering. Use at most two low-priority workers. No change to the default controller.

Replace only the fixed release schedule. On each targeted front foot independently, starting at walking age 40 ms, latch the first **completed** 1 ms bin containing a tarsal ground contact. Begin a cubic 10 ms release on the next walking tick. If no contact arrives by 100 ms of walking, start release then, reaching zero by 110 ms. Pauses freeze the offset and its walking clock but can latch contact. Retain truncated attempts. Use the same rule on both legs with no future contact, cue, or outcome information. As in A111 the experimental onset and sham Jacobians are diagnostic inputs.

### Checks and outcomes

Verify exact physical restoration, unchanged prefix, walking, phase and steering, matching A111 plans and sham traces within 1e−7, and all A111 force and moment checks. Independently reconstruct every release from the archived contact bins. Require full amplitude through the triggering bin, no early release, and zero after the taper when observed. Report timeouts, truncated attempts and releases during pauses. Stop interpretation for validation failures.

Measure late swing at walking ages 45–49 ms. Compare actual lateral position with sham at each branch's first contact from age 40 through 99 ms, including pauses. Apply this same window to A111 fixed releases. Keep missing contacts in the coverage denominator. Require ≥75% coverage, median intended late-swing displacement ≥0.005 mm and median intended contact displacement ≥0.005 mm for each leg and history type. For improved left delivery require a positive median paired contact displacement gain over A111 in N and H on common contacts. Report right-side changes too.

Retain A111 safety criteria in each history type (all up ≥0.8, median minimum-up loss ≤0.01, median peak target step ≤1.25× sham, median path and support ratios ≥0.95). For drift require ≥0.05 rad median paired reduction in the H minus N yaw gap versus sham, positive medians on both cue sides and gait phases and ≥12/16 histories, and a positive lower bound of a 98.75% whole-history percentile interval (10,000 resamples, seed 712000). Require median H yaw reduction ≥0.05 rad, lower median absolute H yaw and median absolute N yaw at most 0.02 rad above sham. Require positive median paired drift improvement versus the corresponding fixed release as well as delivery and safety to claim benefit.

Keep the A111 torque test (≥0.01 body weight × mm median reduction in excess front rightward moment over the first 100 walking ms or available prefix, ≥12 positive history medians and positive median reduction in the lateral-force term). Report later yaw. No mechanistic claim without a passing benefit. These are local interventions, not a continuous policy or independent validation.

## Results

**Contact feedback restored the intended left-foot displacement at ground contact. All four patterns preserved balance, but none reliably reduced rightward drift.** Narrowing the stance gave the largest median gap reduction, 0.26° versus the 2.86° target. Its 98.75% interval included zero. No arm reached the front torque criterion.

![Placement at contact compared with fixed timing and the resulting change in drift](phase2-a112-comparison.png)

### Placement and timing

For a 30 µm request, median left-front displacement at contact ranged from 20.8 to 31.5 µm across the four patterns and two histories. Fixed release measured over the same contact window gave −4.6 to +4.2 µm. On attempts with a contact under both methods, the median left-foot gain ranged from 26.3 to 28.7 µm. Right-front displacement ranged from 14.6 to 23.7 µm with contact release. Its median paired gain was effectively zero in every group. The right foot usually contacted before the fixed offset had tapered away.

| Front foot | Contact triggers | During pause | Truncated before contact | Timeouts | Completed taper |
|---|---:|---:|---:|---:|---:|
| Left | 944/1,000 | 0 | 56 | 0 | 935 |
| Right | 939/1,008 | 48 | 69 | 0 | 912 |

All 16 leg × history × pattern groups passed the placement criteria. All 2,008 attempted releases matched the reconstruction from contact and walking records. Of 1,883 contact triggers, 36 had insufficient remaining walking time to finish the taper. No adjustment expired by timeout. Counts include repeated interventions on shared physical histories.

### Drift and torque

| Pattern | Median drift reduction vs sham (98.75% interval) | Improvement vs fixed | H yaw reduction | N yaw reduction | Positive histories | Later gap reduction |
|---|---:|---:|---:|---:|---:|---:|
| Wider | −0.38° (−0.96 to +0.10) | 0.00° | −0.78° | −0.36° | 5/16 | −0.28° |
| Narrower | +0.26° (−0.02 to +0.93) | +0.18° | +0.18° | −0.02° | 12/16 | +0.67° |
| Both left | +0.06° (−0.22 to +0.74) | +0.08° | +0.75° | +0.35° | 8/16 | +0.20° |
| Both right | −0.15° (−1.02 to +0.16) | −0.01° | −1.13° | −0.85° | 6/16 | −0.68° |

The main comparison includes 129 turns. Later yaw is measured in the 110 turns with walking beyond the first 100 walking ms after the checkpoint. All median changes in excess rightward front moment were below 0.001 body weight × mm in magnitude. The reduction target was 0.01. Narrowing improved the drift gap in 12 histories, but the previously steered fly's own median improvement was only 0.18°.

### Verification and interpretation

All 135 reference trajectories reproduced. Six lacked a second walking window. The 1,032 active branches and 258 unchanged controls stayed upright (minimum up 0.838). Median minimum-up loss was below 0.0005 across comparisons. Median target-step ratios were 0.9999–1.0000, path ratios 0.9918–1.0169 and support ratios 0.9980–1.0003. Maximum sampled force discrepancy was below 7.2 × 10⁻¹⁵. Maximum relative moment error was below 8.2 × 10⁻¹⁶.

The A111 timing limitation was real. Correcting it did not produce the predicted change in front torque. These tests cover the first two front swings and one request size. They do not rule out effects of stance forces or changes involving other legs. A useful next test would measure whether lateral contact force or the position of its line of action accounts for the excess front moment during loaded stance. Keep the controller unchanged until a causal test supports a correction.

[Decisions](phase2-a112-gates.csv) · [Safety](phase2-a112-safety.csv) · [Delivery and release counts](phase2-a112-delivery.csv) · [Individual attempts](phase2-a112-feet.csv) · [Paired changes](phase2-a112-pairs.csv) · [Turns](phase2-a112-turns.csv) · [Validation](phase2-a112-validation.csv)

## Reading the comparison

N is neutral walking on the recorded schedule. H is the previously steered history with the same 10 ms steering transition used in A111. The intervention starts after the first 50 ms of walking with zero subsequent steering. Wider and narrower move the two front feet outward and inward respectively. Left and right request the same lateral direction for both feet. Each target is computed from its corresponding sham and held fixed across release rules.

The foot sensor detects a tarsal ground contact in the previous completed millisecond. A contact during a pause latches release, but the joint command remains fixed until walking resumes. A branch can end before a foot lands or before the release finishes. Truncated attempts and timeouts are counted separately. The test measures contact presence, not a threshold for weight-bearing support.

We compare each foot with its unchanged reference at the same instant, in the requested direction. A111 and A112 are both scored from 40 to just before 100 ms of walking age, including intervening pauses. This is a wider window than the original A111 test. A111 can therefore show a residual displacement at late contact even though its actuator offset has already ended. A paired gain compares those displacements on attempts with contact under both methods.

The drift gap is the extra rightward rotation of H compared with N. A reduction is the unchanged gap minus the intervention gap for the same turn. The comparison with fixed release subtracts A111's reduction within that turn. Each reported median uses the paired measurements directly. Horizontal distance uses 50 ms thorax samples. Support is mean tarsal contact fraction across all legs. The front moment comparison covers the first 100 walking ms after the checkpoint or the available prefix.

## Reproduction

From the repository root with PYTHONPATH=src, run [contact_release.py](../experiments/06_autonomy/contact_release.py) for seeds 657001–657016 in the body environment. In the analysis environment run [contact_release_report.py](../experiments/06_autonomy/contact_release_report.py) and [contact_release_figure.py](../experiments/06_autonomy/contact_release_figure.py). Use pytest on [contact_release_checks.py](../experiments/06_autonomy/contact_release_checks.py) to reconstruct the tables from the [neutral](phase2-a112-N.npz) and [previously steered](phase2-a112-H.npz) archives plus the A110 and A111 references.

The trace and plan columns follow [A111](phase2-a111.md). Feedback arrays are indexed by elapsed millisecond and targeted swing. They contain normalized offset at the end of the bin, walking age at release (−1 before latching), and reason (0 pending, 1 contact, 2 timeout).
