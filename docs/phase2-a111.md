# A111 · Can small lateral front-foot adjustments reduce rightward drift?

## Plan before simulation and analysis

Use the A110 N and H references on the 16 development histories. Retain all 135 original turns and compare all 129 with ≥100 ms walking. Start each intervention immediately after the first 50 ms of walking, at zero further steering. Restore the same simulator and controller checkpoint within each history type. Never carry changes into the next turn. Keep balance feedback, adhesion commands, walking, pauses and gait timing intact. Two low-priority workers maximum.

Compare a sham with four fixed patterns. During the first subsequent swing of each front leg, request 0.03 mm outward on both (widen), inward on both (narrow), left on both (left) or right on both (right). The last two are mirrored asymmetric adjustments in outward coordinates. Use the sham distal tarsus Jacobian at 20 ms into each of the first two subsequent 50 ms walking windows for the swinging leg, damped least squares with 0.04 regularization and a 0.04 rad per-joint cap. Reuse exactly opposite joint offsets for opposite requests. Ramp up over 10 ms from that sample, hold through planned touchdown and taper off over walking ms 60–70 relative to that window start. Freeze through pauses. If time runs out retain the partial exposure. No cue sign, outcome or per-turn selection in the adjustment. This is a local diagnostic.

## Validation and pass criteria

Require exact physical restoration, unchanged prefix and equal walking, steering and gait phase. Require sham poses, controls, up and yaw within 1e−7 of A110. Check forces and moment reconstruction as in A110. Measure actual outward tip change versus sham during the last 5 ms of each targeted swing and at the first subsequent contact sample at or after 40 ms through 70 ms of that walking window (use the same sham time for comparison). Report missing contacts. Require median intended shift ≥0.005 mm for each leg and history type at the late swing sample and positive median at contact with ≥75% coverage. Require all up ≥0.8, median minimum up loss ≤0.01, median peak target step ≤1.25× sham, median post-checkpoint horizontal path length ≥95% of sham and median all-leg contact fraction ≥95% of sham in each history type.

The primary outcome is reduction in the paired H minus N rightward yaw gap over the entire remaining turn. For a benefit require median reduction ≥0.05 rad, positive medians in both cue directions, both starting tripod phases and ≥12/16 histories, and a positive lower bound of a two-sided 98.75% percentile interval (10,000 resamples of whole histories, seed 711000, four arms). Also require median H rightward yaw reduction ≥0.05 rad, lower median absolute H yaw and median absolute N yaw no more than 0.02 rad above sham. This guards against shifting both histories or inducing an opposite bias.

Test the A110 mechanism separately. Require a median reduction ≥0.01 body weight × mm in excess front rightward moment during the first 100 ms of post-checkpoint walking, ≥12 positive history medians and a positive median reduction of the lateral-force term. Report subsequent yaw gap reduction for turns with walking beyond those 100 ms. Claim support only alongside a passing drift and safety result. Keep failures and report all conditions. No production controller changes or fresh validation.

## Primary result

**All four adjustments preserved balance. None produced a reliable reduction in rightward drift.** Narrowing the front stance had the largest median reduction at 0.07°, well short of the 2.86° criterion. The left foot moved during swing but did not make contact within the planned measurement window. The experiment therefore leaves the effect of changing both foot placements at contact unresolved.

![Measured front-foot shifts and reductions in rightward drift](phase2-a111-comparison.png)

| Adjustment | Paired gap reduction (98.75% interval) | H yaw reduction | N yaw reduction | Histories improved | Later gap reduction |
|---|---:|---:|---:|---:|---:|
| Wider | 0.00° (−0.52 to +0.29) | −0.75° | −0.68° | 9/16 | −0.09° |
| Narrower | +0.07° (−0.50 to +0.80) | +0.23° | +0.05° | 10/16 | +0.26° |
| Both left | +0.02° (−0.84 to +0.71) | +0.16° | +0.00° | 9/16 | +0.49° |
| Both right | 0.00° (−0.92 to +0.25) | −0.62° | −0.81° | 9/16 | −0.66° |

The main comparison includes 129 turns. The later comparison includes 110 turns with walking beyond the first 100 ms after the checkpoint. Each column gives separate medians of paired differences. All intervals for the primary outcome include zero. All four median changes in excess front rightward moment were smaller than 0.001 body weight × mm in magnitude. None reached the required 0.01 reduction, and the lateral-force term did not improve in any arm.

### Delivery and stability

The requested shift was 30 µm. Across conditions and history types, late-swing medians were 14.1–15.6 µm on the left and 25.4–28.5 µm on the right. Right contact occurred within the registered window on 115 or 116 of 126 opportunities per arm and history type. The right foot moved 17.5–23.0 µm in the requested direction at contact by group median. Left contact was absent in all 125 opportunities in each group. Missing displacements are undefined, not zero.

All 135 reference trajectories reproduced. Six lacked a second walking window. The 129 eligible turns yielded 1,032 active branches and 258 unchanged controls across the two history types. All stayed upright with a minimum up of 0.838. Median minimum-up loss was below 0.0005 in each comparison. Median peak joint steps matched the controls, median path ratios ranged from 0.999 to 1.010 and contact ratios from 0.998 to 1.002. Maximum sampled force discrepancy was below 7.2 × 10⁻¹⁵. Maximum relative moment discrepancy was below 8 × 10⁻¹⁶.

[Pass criteria and estimates](phase2-a111-gates.csv) · [Safety](phase2-a111-safety.csv) · [Delivery](phase2-a111-delivery.csv) · [Individual steps](phase2-a111-feet.csv) · [Turns](phase2-a111-turns.csv) · [Pairs](phase2-a111-pairs.csv) · [Validation](phase2-a111-validation.csv)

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

## Supplemental timing result

**The left-front contact delay was already present in the unchanged controls.** All 107 complete left-front opportunities per history type first registered contact after 70 ms. This passes the supplemental recurrence threshold. Both control histories also had zero left contacts by 70 ms of elapsed physical time from the targeted window start. Pauses alone do not account for the delay.

| Unchanged control | Complete windows | Truncated before 110 ms | Median first contact from 40 ms onward, walking time |
|---|---:|---:|---:|
| Neutral left | 107 | 18 | 80 ms |
| Previously steered left | 107 | 18 | 85 ms |
| Neutral right | 100 | 26 | 53 ms |
| Previously steered right | 100 | 26 | 55 ms |

All four active conditions also had late left contact on every complete window, with medians of 79–86 ms. The adjustment had tapered to zero by 70 ms. The right foot usually contacted while the adjustment was active. This audit uses the first contact observed from 40 ms onward and does not infer a new touchdown if the foot was already touching at 40 ms.

The next test should keep the lateral adjustment active until each foot senses contact, then release it smoothly with a bounded timeout. Use the same rule on both sides and measure placement at actual contact, stability, torque and drift again. No controller defaults were changed.

[Audit code](../experiments/06_autonomy/front_contact_audit.py) · [Timing by condition](phase2-a111-timing.csv) · [All contact opportunities](phase2-a111-audit.csv). Run the audit after the primary report and before archive verification.
