# 49zzfi · Do the predicted intermediates fire on reduced panels?

## Plan before analysis

Use the original 49zzbv half-panel recordings to verify actual early and total counts in right CB0499, CB0366 and CB0192. These data have one subset per history and differ from the matched 49zzff receptor configuration. Keep all eight histories and verify the 49zzfe CB0480 counts. Use positive connection weights into left CB0480. Score each intermediary, the leading trio and all positive two-edge intermediates from 49zzfh, summing spike counts times the final edge only. Verify each final weight against the original graph.

Report 100 and 1,000 ms. Require mean weighted LB3c minus LB3d ≥1, ≥7/8 strict wins with ≥3/4 per initial reward and ≥3/4 per subset. For subset dependence on LB3c require A to exceed B in ≥14/16 pairwise comparisons and mean A at least 1.5 times mean B with a positive difference. This unpaired effect-size check is descriptive. Report whether right CB0499 accounts for ≥50% of the observed weighted A minus B difference, provided the aggregate difference is positive. No claim of causality or matched-dose replication. If projected and actual rankings disagree, remeasure intermediates within matched histories before considering interventions.

## Results

Right CB0499 and right CB0192 each favored LB3c in all eight reduced-panel histories at both durations. Right CB0366 failed both. Right CB0499 accounted for 75.05% of the observed early A minus B difference in positive weighted relay emissions and 72.78% over the full second. Its A group exceeded its B group in all 16 cross-history comparisons in each window.

All positive intermediates together yielded 955.00 versus 603.25 weighted emissions at 100 ms and 10,496.75 versus 7,390.75 over one second. The latter missed the 1.5 ratio despite all 16 comparisons favoring A. Right CB0192 met the taste criterion but missed the imbalance gate. This separates panel selectivity from the strength difference between the two receptor halves.

These older trials assigned different histories to A and B. They do not prove causal mediation or within-history replication. The next comparison should record the leading relays on matched A and B arms with the 49zzff controls.

Run 49zzfi_reduced.py. [Counts](49zzfi-replay.npz) · [Weighted emission tests](49zzfi-summary.csv)
