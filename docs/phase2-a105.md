# A105 · Does the rightward tendency survive smooth steering removal?

## Plan before simulation and analysis

Repeat A104 with one change. Multiply the original gait input by one minus cubic smoothstep across the first 500 walking ticks (50 ms of walking) in each isolated branch, then hold zero. Stops consume no ticks. Compare to the restored original. Require all A104 validations with the recorded input verified against the tapered original within 1e−10 in place of exact zero. Require archived starting checkpoints and original trajectories to match A104 within 1e−7. Use the same groups and thresholds as A104, no reclassification. Two low-priority workers maximum.

To interpret this as a check on abrupt removal, require median peak target jump across exposed turns ≤1.25 times the original median and lower peak jumps than abrupt removal on ≥90% of exposed turns. Require all branches upright. Report rightward rotation after the fade separately for turns with ≥100 ms walking, requiring ≥0.05 rad median on both cue sides and a positive rightward median in ≥12 histories for persistence beyond the fade. This cannot separate inherited posture from a fixed gait bias. No continuous controller changes.
