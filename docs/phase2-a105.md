# A105 · Does the rightward tendency survive smooth steering removal?

## Plan before simulation and analysis

Repeat A104 with one change. Multiply the original gait input by one minus cubic smoothstep across the first 500 walking ticks (50 ms of walking) in each isolated branch, then hold zero. Stops consume no ticks. Compare to the restored original. Require all A104 validations with the recorded input verified against the tapered original within 1e−10 in place of exact zero. Require archived starting checkpoints and original trajectories to match A104 within 1e−7. Use the same groups and thresholds as A104, no reclassification. Two low-priority workers maximum.

To interpret this as a check on abrupt removal, require median peak target jump across exposed turns ≤1.25 times the original median and lower peak jumps than abrupt removal on ≥90% of exposed turns. Require all branches upright. Report rightward rotation after the fade separately for turns with ≥100 ms walking, requiring ≥0.05 rad median on both cue sides and a positive rightward median in ≥12 histories for persistence beyond the fade. This cannot separate inherited posture from a fixed gait bias. No continuous controller changes.

## Results

**The rightward tendency persisted after the fade.** Across 129 turns with at least 100 ms of walking, the median rotation after the fade ended was 0.289 rad right under left cues (64 turns) and 0.154 rad right under right cues (65 turns). All 16 histories had a rightward median over eligible turns. This includes any pauses after the fade. Whole-turn rightward medians were 0.282 and 0.183 rad respectively.

All original trajectories and starting checkpoints matched, the monitored commands followed the prescribed fade, and every branch stayed upright. Among 133 turns with walking, 132 had smaller peak joint-target jumps than with immediate removal. The median peak was 0.080442 rad against 0.080441 original and 0.516517 with immediate removal. Both smoothness checks passed.

| Cue | Original correct | With fade | Gained / lost on removal | Median benefit of original on correct / missed turns, rad |
|---|---:|---:|---:|---:|
| Left | 55/67 | 4/67 | 1 / 52 | +0.893 / +0.212 |
| Right | 60/68 | 63/68 | 4 / 1 | +0.124 / −0.158 |

The fade left 67/135 turns correct. In **all eight selected left misses**, keeping steering helped by at least 0.05 rad across eight histories (median +0.242 rad). The fly would have missed by more without it. The opposite criterion on the left had zero hits. For right misses with nonpositive delivery, steering hurt by at least 0.05 rad in 4/7 across four histories (median −0.200 rad). The five required hits were absent. The A104 right-side interference result was sensitive to the removal method.

![Individual effects of fading steering](phase2-a105-comparison.png)

These are local interventions on recorded odour histories. Each branch inherits posture and previous turns. A useful next test would compare sustained zero-steering walking from a neutral start with walking from these inherited states, holding gait timing and pauses fixed. This would help distinguish drift generated during walking from carryover. No controller change or independent validation.

[Per turn](phase2-a105-turns.csv) · [Groups](phase2-a105-summary.csv) · [Criteria](phase2-a105-gates.csv) · [Jumps](phase2-a105-jumps.csv) · [After fade](phase2-a105-post.csv) · [Full-turn bias](phase2-a105-bias.csv) · [Histories](phase2-a105-histories.csv) · [Physical traces](phase2-a105-body.npz)

Run [steering_fade.py](../experiments/06_autonomy/steering_fade.py) for seeds 657001–657016 as in A104, then [steering_fade_report.py](../experiments/06_autonomy/steering_fade_report.py). The shared zero field denotes the removal branch, including its initial fade. [Plot both comparisons](../experiments/06_autonomy/steering_removal_figure.py) after scoring. Run pytest on [steering_delivery_checks.py](../experiments/06_autonomy/steering_delivery_checks.py) to reconstruct A103–A105 from the archived data.
