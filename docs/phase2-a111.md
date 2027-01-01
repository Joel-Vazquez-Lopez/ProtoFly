# A111 · Can small lateral front-foot adjustments reduce rightward drift?

## Plan before simulation and analysis

Use the A110 N and H references on the 16 development histories. Retain all 135 original turns and compare all 129 with ≥100 ms walking. Start each intervention immediately after the first 50 ms of walking, at zero further steering. Restore the same simulator and controller checkpoint within each history type. Never carry changes into the next turn. Keep balance feedback, adhesion commands, walking, pauses and gait timing intact. Two low-priority workers maximum.

Compare a sham with four fixed patterns. During the first subsequent swing of each front leg, request 0.03 mm outward on both (widen), inward on both (narrow), left on both (left) or right on both (right). The last two are mirrored asymmetric adjustments in outward coordinates. Use the sham distal tarsus Jacobian at 20 ms into each of the first two subsequent 50 ms walking windows for the swinging leg, damped least squares with 0.04 regularization and a 0.04 rad per-joint cap. Reuse exactly opposite joint offsets for opposite requests. Ramp up over 10 ms from that sample, hold through planned touchdown and taper off over walking ms 60–70 relative to that window start. Freeze through pauses. If time runs out retain the partial exposure. No cue sign, outcome or per-turn selection in the adjustment. This is a local diagnostic.

## Validation and pass criteria

Require exact physical restoration, unchanged prefix and equal walking, steering and gait phase. Require sham poses, controls, up and yaw within 1e−7 of A110. Check forces and moment reconstruction as in A110. Measure actual outward tip change versus sham during the last 5 ms of each targeted swing and at the first subsequent contact sample at or after 40 ms through 70 ms of that walking window (use the same sham time for comparison). Report missing contacts. Require median intended shift ≥0.005 mm for each leg and history type at the late swing sample and positive median at contact with ≥75% coverage. Require all up ≥0.8, median minimum up loss ≤0.01, median peak target step ≤1.25× sham, median post-checkpoint horizontal path length ≥95% of sham and median all-leg contact fraction ≥95% of sham in each history type.

The primary outcome is reduction in the paired H minus N rightward yaw gap over the entire remaining turn. For a benefit require median reduction ≥0.05 rad, positive medians in both cue directions, both starting tripod phases and ≥12/16 histories, and a positive lower bound of a two-sided 98.75% percentile interval (10,000 resamples of whole histories, seed 711000, four arms). Also require median H rightward yaw reduction ≥0.05 rad, lower median absolute H yaw and median absolute N yaw no more than 0.02 rad above sham. This guards against shifting both histories or inducing an opposite bias.

Test the A110 mechanism separately. Require a median reduction ≥0.01 body weight × mm in excess front rightward moment during the first 100 ms of post-checkpoint walking, ≥12 positive history medians and a positive median reduction of the lateral-force term. Report subsequent yaw gap reduction for turns with walking beyond those 100 ms. Claim support only alongside a passing drift and safety result. Keep failures and report all conditions. No production controller changes or fresh validation.

## Reading the comparison

N is the neutral walking history. H previously steered, with steering smoothly removed as in A110. Within each history, a branch starts from the same simulator checkpoint and replays exactly the same prefix before the intervention. The sham supplies the swing-foot Jacobian that converts the lateral request into seven joint offsets. The sign of this fixed vector changes between conditions. The simulation computes the subsequent body motion, contacts and balance responses.

| Arm | Left front | Right front |
|---|---|---|
| Sham | Unchanged | Unchanged |
| Widen | Outward | Outward |
| Narrow | Inward | Inward |
| Left | Outward | Inward |
| Right | Inward | Outward |

The placement data use walking time. Late swing is the mean over walking ms 45–49 of the targeted half-cycle. Contact is the first 1 ms bin with any tarsal ground contact from walking ms 40 through 70, limited by available data. This can include a foot already on the ground. Each displacement is measured relative to sham at the same time and signed toward the request. The last targeted swing may end before the taper completes.

The drift gap is the extra rightward rotation of H compared with N. Each reported reduction subtracts the intervention gap from the unchanged gap within the same turn. Positive reductions favour the intervention. Changes to H and N separately help detect a generic turn bias. Horizontal path length sums thorax displacements between 50 ms samples. Contact fraction is the mean across all six legs and physics ticks. The moment comparison uses the first 100 ms of walking or all available walking when shorter. The later yaw comparison starts after those 100 walking ms and includes subsequent pauses.

## Reproduction

From the repository root with PYTHONPATH=src, run [front_placement.py](../experiments/06_autonomy/front_placement.py) for seeds 657001–657016 in the body environment. In the analysis environment run [front_placement_report.py](../experiments/06_autonomy/front_placement_report.py) followed by [front_placement_figure.py](../experiments/06_autonomy/front_placement_figure.py). Use pytest on [front_placement_checks.py](../experiments/06_autonomy/front_placement_checks.py) to verify the tables from the [neutral](phase2-a111-N.npz) and [previously steered](phase2-a111-H.npz) archives against A110.

The 1 ms trace columns are six tarsal contact fractions (LF, LM, LH, RF, RM, RH), two outward tip positions (LF, RF), front rightward moment and its lateral-force component. Each plan row stores the leg index, seven actuator indices, seven joint offsets, the three-axis request and the flattened 3 × 7 Jacobian.

## Supplemental contact audit plan after the primary score

The registered 40–70 ms walking-time check found no left-front contact in any active arm. Before examining additional timing data, compare the same windows in sham, verify leg identity and trace first observed tarsal contact from 40 ms to the next swing at 110 ms in walking time. Report right and left separately. Also check elapsed physical time through any pauses and count truncated opportunities. Treat late contact as recurring only if ≥75% of complete left-front windows first contact after 70 ms on both sham histories. Report whether the first contact occurs while the pulse is still active. This audit is descriptive and cannot rescue a failed placement test. Retain the original outcomes and missing values.
