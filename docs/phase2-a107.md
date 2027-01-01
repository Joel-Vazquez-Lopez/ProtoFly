# A107 · Inherited physical state or the last 50 ms of steering?

## Plan and pass criteria before analysis or simulation

Cross two physical histories with two steering waveforms. N starts from A106 walking with zero steering since warmup. H starts from the A81 steered history. The 0 waveform is zero throughout the branch. F is the exact steering recorded at the gait boundary during A105's fade, zero after the first 500 walking ticks. Use the same walk/stop schedule, gait phase, adhesion and support feedback. No cumulative interventions. Reuse H0 (A104), HF (A105) and N0 (A106), simulate NF from the restored N checkpoint and repeat N0 as a sham. Do not select by direction or outcome.

Crossing commands can introduce a jump. Also simulate two smooth crossovers. For NF ease from zero to F, for H0 ease from F to zero. Use cubic smoothstep on walking ticks 1–100 (10 ms), then the assigned waveform exactly. HF and N0 remain unchanged. Repeat the original H trajectory for restoration checks. Two low-priority workers maximum.

Verify checkpoints restored exactly within each history, H starts against A104/A105, N sham and H original poses, controls and 1 ms up against A106 and A81 within 1e−7. Require matching walking and gait time across arms, recorded gait inputs within 1e−10 of prescribed waveforms, and A106 post-window yaw and pair counts reproduced within 1e−7. Retain all 135 turns and score the same 129 with ≥100 ms walking after excluding the first 50 ms of walking from measured yaw. Right positive in radians. Report full yaw, minimum up and peak actuator target jumps. Require up ≥0.8 for interpretation. For each smooth crossover require median peak jump on the 133 exposed turns ≤1.25 times that of its native arm (HF or N0) and lower than the abrupt crossover in ≥90% of exposed turns. If smoothness fails, flag that comparison as unresolved.

## Attribution

Per turn compute state effects H0−N0 and HF−NF, fade effects NF−N0 and HF−H0, and interaction (HF−H0)−(NF−N0). Average the two state effects and the two fade effects separately. Verify their sum equals HF−N0. Report all four simple effects, the averages and interaction for exact and smooth comparisons. Smooth estimates include the history-specific 10 ms transition. They test sensitivity to the switch.

For either average to count as a recurring rightward contribution require median ≥0.05 rad, positive medians on both cue sides and in ≥12/16 histories, in both comparisons. Apply symmetric criteria to leftward effects and interaction. Call one contribution larger only if it passes and the paired difference between averages in its favour meets the same criteria in both comparisons. Give 95% percentile intervals for pooled medians by resampling 16 whole histories 10,000 times with replacement, seed 707000. Report disagreements without changing criteria. Physical history includes posture, velocities, contacts and feedback memory. This does not isolate joint angles alone. No controller changes or independent validation claims.

## Results

**The state inherited from previous movement had the larger effect in both comparisons.** With identical steering waveforms, starting from the previously steered history increased later rightward rotation by a median 6.5°. When we eased the crossover over 10 ms to avoid a sudden joint command, the estimate was 9.0°. Both comparisons found a positive median state effect in 15/16 histories and on each cue side.

![Contributions to later rightward rotation with exact and smoothed command switches](phase2-a107-comparison.png)

| Median paired effect, degrees | Exact switch (95% interval) | Smooth switch (95% interval) | Registered result |
|---|---:|---:|---|
| Inherited state | +6.50 (5.41 to 7.65) | +9.04 (7.54 to 11.26) | Passed |
| Last steering fade | +3.60 (1.74 to 4.72) | +0.13 (−0.58 to 0.90) | Failed consistency |
| State minus fade | +4.81 (1.87 to 6.55) | +9.89 (7.95 to 11.62) | State larger |
| Interaction | −1.84 (−3.72 to −0.07) | −0.05 (−0.85 to 1.16) | Below threshold |

These are medians across the same 129 eligible turns. Intervals resample whole histories. The state advantage was smallest on right cues under exact switching (+0.0043 rad), so the pooled difference should not be assumed equally large on both sides. The fade passed the rightward threshold only with the abrupt switch. Smoothing alters the first 10 ms of the waveform as well as the jump. A role for those first ticks remains possible.

### What changed when we switched commands?

The median peak joint-target step was about 0.0804 rad in the native arms. Immediately adding or removing steering raised this to 0.5135 and 0.5165 rad respectively. The 10 ms transitions brought both medians within 0.01% of their native controls and reduced the peak on 131/133 exposed turns in each comparison. Both smoothness checks passed.

| Paired effect in radians | Exact | Smooth |
|---|---:|---:|
| State effect with zero steering | +0.1260 | +0.1651 |
| State effect with fade | +0.1188 | +0.1653 |
| Fade effect from neutral | +0.0634 | +0.0024 |
| Fade effect from inherited state | +0.0438 | +0.0034 |

The effect of prior movement persisted whether the final steering was removed or retained. The previously steered fly also carries joint velocities, body motion, foot contacts, actuator targets and ongoing balance corrections. A107 does not establish that joint angles alone caused the drift. The next test should separate motion from configuration at matched gait phase and check for artificial ground impulses before interpreting a swap.

### Verification and data

All 16 histories reproduced their reference trajectories, gait times, steering inputs and the A106 measurements. All six conditions stayed above the 0.8 upright threshold, with a minimum of 0.825. All 135 turns are retained. Six provided less than 100 ms of walking, including two without walking. These are development replays with no controller changes.

[All turns](phase2-a107-turns.csv) · [Full and post-window yaw](phase2-a107-summary.csv) · [Paired contrasts](phase2-a107-contrasts.csv) · [Histories](phase2-a107-histories.csv) · [Effects by cue and intervals](phase2-a107-stats.csv) · [Jump checks](phase2-a107-jumps.csv) · [Criteria](phase2-a107-gates.csv)

## How to read the comparison

| Starting history | No steering during reversal | Recorded final fade |
|---|---|---|
| Neutral walking from warmup | N0, repeat of A106 | NF, transplant the A105 waveform |
| Previously steered | H0, immediate removal from A104 | HF, fade from A105 |

The two rows follow identical walking and pause schedules. Each column supplies identical steering to both rows in the exact comparison. An abrupt switch can change joint targets at the first walking tick. In the smooth comparison only the two crossed cells change. NFsoft eases into the recorded fade and H0soft eases out of it over 10 ms. For the remaining 40 ms they receive the same inputs as NF and H0 respectively. After 50 ms of walking, all four arms receive zero steering.

Every branch starts from its own history at the reversal boundary. We compare subsequent heading changes from the end of the first walking window, including any later pauses. A positive interaction means the fade adds more rightward rotation from a previously steered start. Each contrast is calculated per reversal before taking a median. Medians do not necessarily add up.

## Reproduction

From the repository root with PYTHONPATH=src, run [steering_cross.py](../experiments/06_autonomy/steering_cross.py) in the body environment for seeds 657001–657016. In the analysis environment run [steering_cross_report.py](../experiments/06_autonomy/steering_cross_report.py) followed by [steering_cross_figure.py](../experiments/06_autonomy/steering_cross_figure.py). Run pytest on [steering_cross_checks.py](../experiments/06_autonomy/steering_cross_checks.py) to reconstruct results from archived traces. The [new archive](phase2-a107-body.npz) contains the crossed branches and reference replays. The analysis also reads the existing A81 and A104–A106 records.
