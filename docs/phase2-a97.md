# A97 · Is the right-front association specific to that leg?

## Plan before analysis

A96 identified right-front joint-angle divergence in the same histories used for this follow-up. Larger right-front differences might simply accompany larger whole-body changes. Use only archived A96 measures and unchanged A95 walking commands. Compare large-gap and smaller-gap targets within the same recording and walking state at onset. Use the RMS of the other five legs' angle differences as the matching variable. Require it to be within a factor of two, using 10⁻⁸ rad as a common floor. Pair without replacement by minimum absolute log ratio, greedily taking the closest available pair first and breaking ties by target epoch then request. Use one observation per recording and target turn selected as in A96. Repeat on all observations as a sensitivity check. Never match a turn to itself.

Report counts of matched and unmatched observations, positive right-front differences, median paired difference, and positive within-recording median differences. For a specificity signal require ≥20 matches across ≥8 recordings, a strictly positive difference in ≥2/3 of matches, ≥75% positive recording medians and a positive pooled median, in both analyses. Count ties as nonpositive. Report the other-leg balance after matching. No relaxation if overlap is insufficient. This post-selection check cannot validate the original screen or prove causality. Do not tune a controller.

## Result

**The specificity check failed.** In the unique-target comparison only 18 pairs met the matching conditions against 20 required. Thirteen had larger right-front angle differences for the large-gap observation, with positive medians in 10/12 recordings. On all observations the sample was large enough but only 20/32 differences were positive (62.5% against 66.7% required). Eleven of 14 recording medians were positive. The matching limits were kept fixed.

| Measure | Unique targets | All observations |
|---|---:|---:|
| Available observations | 110 | 168 |
| Matched pairs | 18 | 32 |
| Unmatched large / small | 20 / 54 | 28 / 76 |
| Median right-front difference, rad | +0.001515 | +0.000611 |
| Median other-leg RMS, large / small, rad | 0.003176 / 0.003732 | 0.003221 / 0.003732 |
| Median ratio of larger to smaller other-leg RMS | 1.286 | 1.225 |

The initial association remains a lead. The same data selected the leg and tested specificity, and many observations had no comparable match. Do not treat this as proof of a right-front mechanism. A useful next test would compare small matched changes in right-front and left-front joint targets applied smoothly from identical checkpoints, with unmodified controls and measurements of foot contact, rotation and balance. The controller would receive no information about the intended turn.

[Inputs](phase2-a97-inputs.csv) · [Matches](phase2-a97-matches.csv) · [Results](phase2-a97-summary.csv) · [Analysis](../experiments/06_autonomy/leg_specificity.py)
