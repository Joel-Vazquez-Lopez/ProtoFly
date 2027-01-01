# A110 · Which leg asymmetries accompany persistent rightward drift?

## Plan before simulation and analysis

Replay A109's unchanged N0 (neutral) and H0soft (previously steered) branches for all 135 turns on the same 16 development recordings. Compare the 129 turns with ≥100 ms walking from the end of their first 50 ms of walking, when the steering input is zero. Keep pauses. No perturbation or tuning. At most two low-priority workers.

Record the seven actuated angles of each leg and distal tarsus position at the checkpoint and every 1 ms thereafter. Measure forward, outward and vertical tip position relative to the thorax in a level heading frame and straight-line distance from coxa to tip. At every 0.1 ms physics tick measure tarsal ground contact presence, per-leg forward, outward and vertical ground reaction and rightward moment about the whole-fly centre of mass. Separate the forward-force, lateral-force and contact-couple terms. Accumulate in 1 ms bins. Gross vertical reactions include adhesion-related loads.

Require sham poses, controls, 1 ms up and post-window yaw within 1e−7 of A109, matched gait times, walking flags and zero steering after the checkpoint. Require all upright (up ≥0.8), finite data and matching leg and joint identities. Verify forces against FlyGym at 50 ms boundaries to 1e−7 absolute or 1e−8 relative. Require integrated absolute ground moment discrepancy versus the root constraint wrench ≤1% of gross absolute leg moment, including non-leg ground contacts in the check. Stop interpretation on mismatch.

## Pass criteria

For front, middle and hind pairs, mirror right yaw and roll, keep pitch, and take left minus mirrored right. For rightward torque sum the two signed leg moments. Contrast H minus N within the same turn. Report all six legs, checkpoint geometry, first 50 ms averages, remaining averages and whole-period averages. Report how many turns have a later period. Positive yaw means right.

Screen the 7 joint, 4 geometry, contact fraction, 3 force and total moment features per pair. Require a whole-period absolute median difference ≥0.02 rad, 0.02 mm, 0.05 contact fraction, 0.05 body weights or 0.02 body weight × mm respectively. Require matching sign in both cue sides, both starting tripod phases, early and later pooled medians and ≥12/16 history medians. To track the size of drift also require Spearman correlation with the paired rightward yaw gap ≥0.30 after orienting by median sign, positive within each side and each phase, and positive in ≥12 histories. Zero variance is uninformative. Report checkpoint associations with later yaw for geometry and angles separately. Use ranks with average ties.

Test the 48 whole-period correlations together by a two-sided maximum absolute correlation reference from 10,000 random whole-history sign flips of the centred yaw ranks (seed 710000). Require adjusted p ≤0.05 for a lead. Treat this as a clustered diagnostic under a sign-symmetry assumption. Call a pair a linked mechanical candidate only if it has both a passing joint or placement measure and a passing force or rightward moment measure with positive excess rightward moment. Contact alone cannot qualify. If none pass, report partial patterns without declaring a cause. Simultaneous associations cannot establish causation or a feedback rule.

## Results

**The front legs produced the clearest extra rightward torque.** The middle and hind pairs showed different asymmetries, and their median changes in torque opposed the rightward turn. Three of 48 measurements passed the individual criteria. **No pair passed the combined geometry and force test.** This trace identifies a lead for intervention, without establishing which change caused the drift.

| Passing measure | Median H minus N | Early | Later | Signed rank correlation | Adjusted p |
|---|---:|---:|---:|---:|---:|
| Front pair rightward moment, body weight × mm | +0.0437 | +0.0035 | +0.0530 | +0.430 | 0.0179 |
| Middle left-minus-right vertical reaction, body weights | −0.0646 | −0.0218 | −0.0546 | −0.536 | 0.0017 |
| Hind left-minus-right outward placement, mm | −0.0484 | −0.0352 | −0.0480 | −0.513 | 0.0028 |

![All 48 measured differences and their associations with rightward rotation](phase2-a110-comparison.png)

### Where the turning forces appear

The front pair's excess rightward moment was positive in 14 of 16 history medians. It was +0.0433 on left cues and +0.0454 on right cues. It increased after the first 50 ms. The association with drift varied by starting phase (ρ = 0.829 versus 0.133). The median change in the contribution of lateral forces acting at a fore–aft distance from the centre of mass was +0.0361 body weight × mm, compared with +0.0045 from forward forces acting off the midline.

| Leg | Change in rightward moment, body weight × mm | Outward placement, mm | Vertical reaction, body weights | Contact change, percentage points |
|---|---:|---:|---:|---:|
| Left front | +0.0206 | −0.0177 | −0.1220 | −2.16 |
| Right front | +0.0145 | +0.0130 | −0.0677 | −1.22 |
| Left middle | −0.0073 | +0.0036 | −0.0494 | −1.14 |
| Right middle | −0.0122 | −0.0196 | +0.0021 | +0.77 |
| Left hind | −0.0177 | −0.0251 | +0.0886 | +0.68 |
| Right hind | −0.0013 | +0.0222 | −0.0042 | +0.13 |

Values are medians of within-turn differences. Separate medians need not sum to the pair median. Middle and hind pair moments changed by −0.0255 and −0.0180 body weight × mm. Middle contact asymmetry had the strongest absolute whole-period correlation (ρ = −0.679) but shifted by only −1.68 percentage points against a 5-point criterion. A vertical reaction difference can reflect load redistribution and does not directly generate yaw.

### Why the cause remains open

No joint-angle contrast passed every criterion. At the checkpoint, the largest absolute descriptive correlations with subsequent drift were front coxa yaw (ρ = 0.423) and roll (ρ = 0.418). Their whole-period differences were small. Front outward placement changed sign between early and later windows (+0.0075 to −0.0379 mm). Hind outward placement passed, but the hind pair had no passing force or moment measure. The data are compatible with redistribution across legs and with compensatory motion.

A direct next test would apply small mirrored front-leg lateral placement adjustments from identical checkpoints and measure whether the lateral-force torque changes first, followed by a reduction in rightward drift. Include sham and opposite-direction controls and check for unintended changes in support. The present analysis changes no behaviour.

### Validation

All 135 reference turns reproduced. Of 129 eligible turns, 128 had a later window. The two starting phases contained 62 and 67 turns. Each history type contributed 54,550 ms of matched measurements. Minimum up was 0.838. Maximum sampled force discrepancy was below 7.2 × 10⁻¹⁵. Integrated absolute moment disagreement was 4.46 × 10⁻¹⁶ of gross leg moment. The 48-test adjustment applies only to the whole-period correlations. No independent panel was used.

[Validation](phase2-a110-validation.csv) · [Turn timing and yaw](phase2-a110-turns.csv) · [All criteria](phase2-a110-screen.csv) · [Linked candidates](phase2-a110-linked.csv) · [Checkpoint](phase2-a110-checkpoint.csv) · [Histories](phase2-a110-histories.csv) · [Leg medians](phase2-a110-medians.csv)

## Reading the measurements

N is the neutral walking history. H previously steered and then received the 10 ms steering transition used in A107–A109. The original turn schedule determines the analysis intervals only. For each of 129 qualifying turns, the checkpoint is immediately after the first 50 ms of walking. The first 50 ms **after** this checkpoint is the early period. Later measurements include any remaining pauses. Phase 0 denotes an even number of completed walking windows at the checkpoint and phase 1 an odd number.

The [leg table](phase2-a110-legs.csv) contains actual joint coordinates for each leg, plus distal tarsus segment origins and coxa-to-tarsus distances. The [pair table](phase2-a110-pairs.csv) measures how much the left–right difference changes from N to H. For instance, a positive forward difference means the left tarsus moved forward relative to the right in H compared with N. Outward is positive away from the midline on each side. Height uses the thorax origin as zero. Contact is the fraction of ticks with at least one active tarsal ground contact.

Fx, Fout and Fz are forward, outward and vertical reaction forces in body weights. For moments, x is forward and y is left from the centre of mass. Rightward moment equals yFx minus xFy minus the vertical contact couple. The couple column includes the minus sign. Pair moments sum the signed moments from the left and right legs. Large opposing moments can cancel, and ground torque changes angular momentum rather than directly specifying thorax heading. The start row gives instantaneous geometry only.

The screen reports signed rank correlations. Oriented correlations multiply those values by the sign of the whole-period median difference. A lead needs a consistent shift of sufficient size as well as a reliable association with the size of the drift. Checkpoint correlations are descriptive and separate from the 48 whole-period tests.

## Reproduction

From the repository root with PYTHONPATH=src, run [leg_asymmetry.py](../experiments/06_autonomy/leg_asymmetry.py) for seeds 657001 through 657016 in the body environment. Then run [leg_asymmetry_report.py](../experiments/06_autonomy/leg_asymmetry_report.py) in the analysis environment. Run [leg_asymmetry_figure.py](../experiments/06_autonomy/leg_asymmetry_figure.py) to regenerate the figure. Use pytest on [leg_asymmetry_checks.py](../experiments/06_autonomy/leg_asymmetry_checks.py) to reconstruct the tables from the [neutral](phase2-a110-N.npz) and [previously steered](phase2-a110-H.npz) physical archives and A109's references. Arrays ending in trace have dimensions milliseconds × six legs × 19 fields in the order defined by FIELDS in the recording script.
