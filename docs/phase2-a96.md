# A96 · Which legs differ before later steering diverges?

## Plan before analysis

Use the untouched A95 pre-intervention checkpoints for all 168 A91 pairs, independent of A95 outcomes. Map the seven actuated hinge coordinates per leg from the same local physics model. Compare original and returned histories at turn onset using the root-mean-square difference in the seven joint angles per leg (wrapped radians), root-mean-square difference of joint rates (rad/s), and change of tarsal ground contact presence. For legs with tarsal contact in both states also report differences in mean horizontal contact-point velocity projected into each thorax heading frame. Point counts can differ. These are geometric measurements, not inferred force or proof of slip.

Compare the 60 pairs with ≥0.05 rad original yaw differences to the remaining 108. For each leg and each measure compare pooled medians (means for binary contact), then within each recording compare medians or contact frequencies between groups. Require ≥10 informative recordings, a strictly positive difference in ≥75% of informative recordings, a positive pooled difference and a positive pooled difference separately for each lag and each cue direction. Ties count against. Require the same within-history direction threshold after retaining just the shortest available lag per unique seed and target epoch (break ties by earliest request), with ≥8 informative recordings. Retain all measures and all six legs, including failures and missing contact velocities.

This is an exploratory screen for a subsequent matched perturbation. No hypothesis tests or biological inference. A passing measure is a lead only. Do not select controller thresholds or promote any controller. Report A95 separately.
