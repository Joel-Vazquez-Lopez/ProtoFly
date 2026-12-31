# A96 · Which legs differ before later steering diverges?

## Plan before analysis

Use the untouched A95 pre-intervention checkpoints for all 168 A91 pairs, independent of A95 outcomes. Map the seven actuated hinge coordinates per leg from the same local physics model. Compare original and returned histories at turn onset using the root-mean-square difference in the seven joint angles per leg (wrapped radians), root-mean-square difference of joint rates (rad/s), and change of tarsal ground contact presence. For legs with tarsal contact in both states also report differences in mean horizontal contact-point velocity projected into each thorax heading frame. Point counts can differ. These are geometric measurements, not inferred force or proof of slip.

Compare the 60 pairs with ≥0.05 rad original yaw differences to the remaining 108. For each leg and each measure compare pooled medians (means for binary contact), then within each recording compare medians or contact frequencies between groups. Require ≥10 informative recordings, a strictly positive difference in ≥75% of informative recordings, a positive pooled difference and a positive pooled difference separately for each lag and each cue direction. Ties count against. Require the same within-history direction threshold after retaining just the shortest available lag per unique seed and target epoch (break ties by earliest request), with ≥8 informative recordings. Retain all measures and all six legs, including failures and missing contact velocities.

This is an exploratory screen for a subsequent matched perturbation. No hypothesis tests or biological inference. A passing measure is a lead only. Do not select controller thresholds or promote any controller. Report A95 separately.

## Measurement details

[Joint mapping](phase2-a96-mapping.csv) comes from the model's actuated leg order. Each leg contributes three coxa, two femur, one tibia and one tarsus hinge. The comparison uses the pre-intervention joint positions and rates from the unchanged control. Angle and rate differences are RMS across those seven coordinates. Contact is binary per leg. For feet touching in both histories, the horizontal velocity of the contacting material points is averaged within each foot, expressed in that fly's heading frame and then compared by Euclidean distance. Legs without shared contact are absent from this last measure only.

The screen uses one median per recording and outcome group for continuous variables, and the fraction of cases with a different contact state for the binary measure. Only recordings containing both outcome groups with usable data enter a given denominator. The unique-target check selects requests before excluding missing contact velocity. The sample shares the same brain recordings and physical model across measures. A positive result identifies a candidate for a causal intervention.

## Result

**One of 24 measures passed the exploratory screen.** The median RMS difference in the seven right-front leg angles was 0.00452 rad for the 60 large gaps versus 0.00123 rad for the 108 smaller ones. The comparison was positive in 13/16 recordings and 12/15 informative recordings with one observation per target. The pooled difference was positive for both cue sides and both later turns. The left hind leg reached 12/16 but only 11/15 in the unique-target comparison. No joint-rate, contact-frequency or contact-velocity measure met the full criteria.

![Recording-level differences across legs and measures](phase2-a96-screen.png)

The differences are small. Right-front posture could reflect a broader body change. [A97](phase2-a97.md) checks that possibility on the same recordings. This analysis identifies an association with differences in rotation, not a way to correct a missed turn.

[Every leg](phase2-a96-legs.csv) · [All 24 measures](phase2-a96-summary.csv) · [Recording contrasts](phase2-a96-gaps.csv) · [Analysis](../experiments/06_autonomy/leg_context.py)
