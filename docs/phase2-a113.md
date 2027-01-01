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

## Results

**Changes in sideways force dominated the extra front-leg torque.** The force contribution was rightward in all 16 history medians. Its paired advantage over contact location passed both ways of defining the contact centre. Larger force contributions tracked larger rightward yaw gaps (Spearman ρ = 0.443, positive in 13/16 histories). The association was weaker on left cues (0.243 versus 0.618 on right cues) and in phase 1 (0.176 versus 0.733 in phase 0).

![Force and contact location compared across histories](phase2-a113-comparison.png)

Values below are medians of turn averages in body weight × mm, with 95% whole-history bootstrap intervals. Positive means rightward. Each row is summarized separately, so only the underlying tick and turn contributions add exactly.

| Term | Force-weighted centre | Simple centre | Recurring effect |
|---|---:|---:|---|
| Sideways force | +0.05955 [0.04105, 0.06803] | +0.05952 [0.04101, 0.06802] | Right |
| Fore–aft contact location | +0.00045 [−0.00131, 0.00121] | +0.00049 [−0.00125, 0.00120] | Failed |
| Force minus location | +0.05678 [0.03704, 0.06462] | +0.05679 [0.03704, 0.06456] | Right |
| Unmatched stance | −0.01398 [−0.01885, −0.00854] | Same | Left |
| Within-foot residual | −0.000003 | −0.000009 | Failed |
| Total front lateral moment | +0.03606 [0.02960, 0.04405] | Same | Right |

The total tracked yaw (ρ = 0.387, 14/16 positive). Unmatched stance opposed the excess in all 16 history medians (ρ = −0.539). This term combines contact timing and the force during those unmatched ticks. Non-tarsal front contacts contributed zero throughout, so their correlation is undefined.

### What the feet did

Across 545,500 ticks per replay arm, the left front foot was grounded in both replays on 185,215 ticks, in N alone on 25,194 and in H alone on 12,666. Right front counts were 303,040, 31,197 and 9,774 respectively. All 129 pairs had some shared stance for each foot.

During shared stance the median paired change in leftward ground reaction was −0.06294 body weights on the left foot and −0.02939 on the right. Both shifts favour a right turn because the feet act ahead of the centre of mass. Median force contributions during shared stance alone were +0.07393 and +0.04738. Averaged over the entire turn, these became +0.02458 and +0.02127. Unmatched stance offset more of the left foot's contribution (−0.01467 versus +0.00269 on the right). Overall lateral moments were +0.00878 on the left and +0.02426 on the right.

| Window | Turns | Force | Location | Unmatched | Total lateral |
|---|---:|---:|---:|---:|---:|
| First 50 ms after checkpoint | 129 | +0.02484 | +0.00702 | −0.00359 | −0.00543 |
| Remainder | 128 | +0.06584 | −0.00166 | −0.01390 | +0.04398 |
| Walking | 129 | +0.05060 | +0.00020 | −0.02132 | +0.03149 |
| Paused | 70 | +0.05553 | −0.00184 | 0 | +0.04276 |

These descriptive windows use the weighted centre. The whole-period finding does not imply immediate rightward torque at steering release. [A110's other moment terms](phase2-a110-pairs.csv) also show why a front-leg intervention needs a whole-body check.

| Pair | Forward force × lateral arm | Lateral force × signed arm | Contact couple | Full moment |
|---|---:|---:|---:|---:|
| Front | +0.00446 | +0.03606 | 0 | +0.04374 |
| Middle | +0.00205 | −0.02774 | 0 | −0.02546 |
| Hind | −0.01199 | −0.00343 | 0 | −0.01802 |

### Verification and limits

Both arms reproduced A110 across 135 turns on seeds 657001–657016. Six turns lacked two walking windows. The 129 eligible pairs included 64 left and 65 right cues. Minimum up was 0.83767. Maximum sampled force discrepancy was 7.11 × 10⁻¹⁵ and maximum history-level relative wrench discrepancy was below 5.5 × 10⁻¹⁶. All replay checks passed, including tick reconstruction within 10⁻⁹ and whole-turn agreement with A110.

These are reused development histories. The split locates the extra torque but cannot determine whether sideways loading initiates the drift or responds to ongoing body rotation. Foot placement could still change the force indirectly. No controller or default changed.

**Proposed A114.** From identical checkpoints, gently vary front-leg lateral loading during sensed stance with mirrored, opposite and sham actuator adjustments. Verify the force changes first, then test subsequent yaw, compensation by the other legs, balance, forward progress and intended steering. Avoid direct body torque or access to cue timing.

### Reproduce

From the repository root with the simulation environment active, export `PYTHONPATH=src` and `OPENBLAS_NUM_THREADS=1`. Run the following to rebuild the tables from the published archives and draw the figure.

```sh
python -m pytest -q experiments/06_autonomy/stance_moment_checks.py
python experiments/06_autonomy/stance_moment_figure.py
```

For a full simulation replay, run the following first.

```sh
for seed in $(seq 657001 657016); do
  python experiments/06_autonomy/stance_moment.py "$seed" || exit 1
done
python experiments/06_autonomy/stance_moment_report.py
```

[Neutral traces](phase2-a113-N.npz) · [Previously steered traces](phase2-a113-H.npz) · [Validation](phase2-a113-validation.csv) · [Contact coverage and shared means](phase2-a113-contacts.csv) · [Turn contributions](phase2-a113-turns.csv) · [Window medians](phase2-a113-summary.csv) · [History medians and correlations](phase2-a113-histories.csv) · [Intervals, subgroup results and criteria](phase2-a113-gates.csv)

The stance arrays use tick × foot (left, right) × channel. Channels are contact count, signed lateral force, signed lateral moment, mean x, weighted x, non-tarsal lateral force and non-tarsal lateral moment. Ignore x when count is zero. In the contact table N_unmatched and H_unmatched are signed contributions averaged over all ticks. The remaining force and moment means use shared ticks only.
