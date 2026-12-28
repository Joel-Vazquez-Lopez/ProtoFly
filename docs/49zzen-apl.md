# 49zzen · Can reducing APL inhibition selectively recruit DPM?

## Plan before analysis

Use the verified 49zzem state at 99.9 ms. Hold all measured arrivals and starting state fixed. Reduce only subsequent same-side APL arrivals by a fraction from zero to one. Test each side separately. Verify native state reconstruction and the APL contribution against the published late mean within 1e-6 mV. With no native spikes, each trial's first crossing occurs for reductions strictly greater than the minimum ratio of voltage gap to removed inhibitory effect over samples with positive relief. Verify the resulting intervals with direct first-crossing replay. Never infer later firing from this calculation.

For each panel, cohort and contact seed require ≥7/8 correct with ≥3/4 per initial reward, using any crossing for LB3c and no crossing for LB3d. A fixed reduction must pass every set. Report the lower and upper bounds per set, their intersection, counts at complete removal, and best worst-set accuracy across all distinct classifications. Also test a shared reduction with either side crossing as the readout and with both sides required. If no setting passes, do not implement a live APL intervention. Check whether trial-to-trial differences in excitation or inhibition account for the overlap before redirecting the search. No changes to the learner.
