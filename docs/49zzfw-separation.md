# 49zzfw · Can any fixed threshold separate upstream responses?

## Plan before analysis

Use 49zzfv signed and positive-only peaks at each of the 377 sources. For each mode and source take the largest of all 64 LB3d and omission peaks as the lowest threshold producing zero control crossings. A spike requires a strict exceedance. Compute the highest possible upper bound allowing ≥7/8 LB3c and ≥3/4 per initial reward for each cohort and each subset and full panel (second smallest peak in each eight, then minimum across six). Require a strictly positive interval wider than 1e-8 mV. Verify with direct counts. Report the best worst-group sensitivity under zero false alarms, and the least false alarms at the required sensitivity using a threshold just below the upper bound. Thresholds must be nonnegative. Report full and subset gates separately as diagnostics. This is an optimistic in-sample feasibility test only.

Partition the 104 persistent targets by the furthest reachable stage among eligible inputs and report their overlap with DPM. If no single threshold works, test whether upstream population information is present before considering new circuit dynamics. No tuning of the live model.

## Results · no threshold transferred across stimulation levels

With zero false alarms the best worst-group sensitivity was 1/8 for positive peaks and 0/8 for signed peaks. Requiring the planned sensitivity cost at least 23/64 and 30/64 false alarms respectively. No source passed across protocols. Left CB0546 alone passed on full positive peaks, with lower and upper bounds 2.0943 and 2.2213 mV. Its subset upper bound fell to 1.6746 mV and the full signed interval was empty. These hypothetical thresholds are below the model's 7 mV gap.

Of 104 persistent targets, 53 had an eligible source crossing only in positive replay, 48 had excitation but no eligible crossing, and three had only excluded sources. DPM overlapped 30, 23 and three respectively. A minimum-error value of −1 indicates impossible sensitivity even at a zero threshold. Diagnostic full and subset analyses each include omission controls.

Run 49zzfw_separation.py. [Bounds](49zzfw-bounds.csv) · [Target classes](49zzfw-targets.csv)
