# A104 · Does steering help even when the fly misses?

## Plan before simulation and analysis

Use the 135 A103 reversals from all 16 development histories. From each identical A81 checkpoint, replace the scalar passed to gait.action_step with zero throughout the turn. Restore and run the original, continuing only on the original trajectory. Keep walking, steering filter, timing, gait phase progression and feedback rules intact. Removing steering can introduce an abrupt change at onset. Measure maximum actuator target jumps and treat results as the local total effect of removal, including transients. Scoring boundaries select branches only. No policy change. Two low-priority workers maximum.

Verify checkpoint state, contacts and controller restoration exactly, original poses, controls and 1 ms up against A81 within 1e−7, both arms' walking, gait phase and internal steering endpoints equal, original yaw against A103 and no-walk trajectories identical within 1e−7. Require original turns 115/135. Flag up below 0.8, retain all turns. No mechanistic conclusion for groups with instability.

## Pass criteria

Use signed yaw change original minus zero, positive when steering helped. In the eight A103 opposed left misses, call steering helpful but insufficient if ≥6 gain ≥0.05 rad across ≥5 histories, with median gain ≥0.05. Call it counterproductive under the symmetric negative criterion. For the seven right misses with nonpositive delivery require ≥5 losses ≥0.05 across ≥4 histories and median ≤−0.05 for active interference. For a directional tendency without new steering require median raw rightward rotation ≥0.05 rad separately under each cue side and positive rightward median in ≥12 histories, no unstable turns. Report correct counts, gains, losses and signed yaw differences by side and original outcome, and exposure to abrupt changes. These are isolated branches with inherited state, not continuous straight walking or fresh validation.

## Results

All checkpoint, trajectory and gait input checks passed, including the two turns without walking. All branches stayed upright. Disabling steering immediately left **68/135 correct**, down from 115. The original controller helped seven of the eight selected left misses by ≥0.05 rad across seven histories (median effect +0.281 rad). It hurt six of the seven selected right misses by ≥0.05 rad across six histories (median −0.260 rad). Both criteria passed. Median rightward rotation without steering was 0.284 rad under left cues and 0.211 under right cues. Each of the 16 histories had a positive rightward median.

| Cue | Original correct | Without steering | Gained / lost on removal | Median benefit of original on correct / missed turns, rad |
|---|---:|---:|---:|---:|
| Left | 55/67 | 5/67 | 1 / 51 | +0.843 / +0.149 |
| Right | 60/68 | 63/68 | 7 / 4 | +0.096 / −0.313 |

![Individual effects of immediate steering removal](phase2-a104-comparison.png)

The largest joint-target step increased in 132/135 turns. Across the 133 with walking, the median peak increased from 0.0804 to 0.5165 rad. An abrupt change can itself rotate the fly. [A105](phase2-a105.md) checks this with a smooth fade.

[Per turn](phase2-a104-turns.csv) · [Groups](phase2-a104-summary.csv) · [Criteria](phase2-a104-gates.csv) · [Rightward rotation](phase2-a104-bias.csv) · [Histories](phase2-a104-histories.csv) · [Physical traces](phase2-a104-body.npz)

Run [steering_removal.py](../experiments/06_autonomy/steering_removal.py) for each seed 657001–657016 in the body environment, then [steering_removal_report.py](../experiments/06_autonomy/steering_removal_report.py) in the analysis environment. Use the repository root with PYTHONPATH=src. The recorded sent arrays contain the scalar passed to the gait at each walking tick. Control arrays retain the internal steering value before intervention.
