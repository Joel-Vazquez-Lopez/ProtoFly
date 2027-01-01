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

## Results

**Neither held target values nor ongoing swing-foot corrections met the criteria for sustaining the extra rightward rotation.** With both interventions active, previously steered flies still rotated a median 10.80° farther right than their matched neutral counterparts (95% whole-history interval 8.05° to 13.19°). This residual was positive in 15/16 histories, with medians of 17.56° on left cues and 7.19° on right cues.

![Rightward yaw gap and paired reductions](phase2-a109-comparison.png)

| Condition | Neutral yaw | Previously steered yaw | Paired gap |
|---|---:|---:|---:|
| Unchanged | 1.42° | 12.49° | 9.46° |
| Retarget holds | 0.68° | 12.24° | 10.56° |
| Suppress corrections | 3.18° | 14.96° | 9.76° |
| Both changes | 2.35° | 15.55° | 10.80° |

Medians are calculated separately for each column. The paired change in the gap is calculated within each turn, so it can differ from subtracting two group medians.

### What the interventions changed

* **Holds.** All 42 native target angles matched exactly between the two histories at all 79 pauses in 70 turns. Actual pause-onset angles differed from those targets. The median largest error was 0.285 rad in N and 0.308 rad in H. Retargeting gave a median gap reduction of 0.00° across 129 turns. On the 70 turns with pauses, the median reduction was −0.49° (95% interval −0.62° to +0.08°). The remaining 59 turns have zero hold effect by design.
* **Corrections.** Every eligible turn had corrections in at least one native history. The native arms applied 385,139 N and 434,233 H nonzero leg-ticks. Suppression reduced both counts to zero. Averaged over the two hold settings, suppression increased rightward rotation by a median 2.09° in N and 2.43° in H. The median paired reduction in the gap was −0.46° (−1.37° to +0.02°). The corrections appear to limit rightward rotation in both histories.
* **Joint effect.** The gap widened by a median 1.13° (0.32° to 1.88°). This fell below the preregistered 2.86° magnitude threshold even in the opposite direction. The median interaction was zero. Neither mechanism qualified as dominant.

### Verification and interpretation

All 135 reference turns reproduced. The 129 turns with at least 100 ms of walking entered the comparison. Each intervention started with identical simulator state to its own reference, including positions and velocities. Steering and gait timing matched throughout. All four conditions stayed upright (minimum up 0.838). All six peak-step checks passed. Median peak joint-target steps were about 0.0804 rad unchanged and after retargeting, 0.0048 rad without corrections and 0.0066–0.0068 rad with both changes.

This tests what sustains drift **after** the first walking window. It does not rule out earlier corrections shaping the starting pose, an effect of position-control stiffness, or individual turns responding differently. The next comparison should trace how hip and leg geometry, contact locations and left–right ground forces differ at that first matched checkpoint. The default controller is unchanged.

[Decisions](phase2-a109-gates.csv) · [Conditions](phase2-a109-summary.csv) · [All effects and intervals](phase2-a109-stats.csv) · [Histories](phase2-a109-histories.csv) · [Pauses](phase2-a109-holds.csv) · [Turns](phase2-a109-turns.csv) · [Paired contrasts](phase2-a109-contrasts.csv) · [Target steps](phase2-a109-jumps.csv) · [Reference checks](phase2-a109-shams.csv)

## How to read the comparison

N is a fly that walked on the recorded schedule without steering since warmup. H previously steered and received [A107](phase2-a107.md)'s 10 ms transition. Their physical states differ. Within N or H all interventions start from exactly the same state after the first walking window. No branch receives further steering. The arms preserve the walk and pause schedule, the gait clock and the normal adhesion commands.

A positive gap means H turned farther right than N. A positive reduction means the intervention narrowed this gap. The hold and balance effects average the reduction over both settings of the other intervention. The joint effect compares native and both directly. An interaction indicates that the hold effect changed when corrections were suppressed. Each contrast is calculated per turn before taking the median. N_ and H_ columns give the same contrasts on each history's yaw separately. A smaller gap can arise from either trajectory changing.

The leg-tick count measures the number of nonzero correction applications across six legs at 0.1 ms resolution. Target differences are maximum absolute differences over the 42 actuated joint angles, in radians. A hold error is the distance from the stored target to the measured pose at pause onset using that same maximum. The diagnostic ramps to the measured pose over 5 ms, holds it fixed and returns over 5 ms. Position control remains enabled.

## Reproduction

From the repository root with PYTHONPATH=src, run [hold_balance.py](../experiments/06_autonomy/hold_balance.py) for seeds 657001–657016 in the body environment. In the analysis environment run [hold_balance_report.py](../experiments/06_autonomy/hold_balance_report.py) followed by [hold_balance_figure.py](../experiments/06_autonomy/hold_balance_figure.py). Use pytest on [hold_balance_checks.py](../experiments/06_autonomy/hold_balance_checks.py) to reconstruct the tables from the [physical archive](phase2-a109-body.npz) and the A107 references. For turns without a pause, the source column names the equivalent branch reused.
