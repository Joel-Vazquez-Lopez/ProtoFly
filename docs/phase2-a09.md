# A09 · Does the six-type result survive recurrence?

## Plan before simulation

Run the intact A06 circuit from rest for each seed with its original first 500 ms of paired stimulation and then 500 ms without pulses. Restore the same initial conditions before each comparison. Test intact, zero only the two CB0564 → DNa02 weights, and zero only the 12 direct weights from the six A06 types onto DNa02. No other intervention. Verify the intact driven prefix against every A06 spike in monitored groups and check pulse timing, manipulated edge identities and weight counts. Preserve recurrence and report separate driven and post-drive DNa02, forward DNg100 counts, whole-network totals and 50 ms clipped target sums. Diagnostic only.

Require a positive intact post gap and positive full target sum on both seeds. For each intervention require ≥40% reduction in both absolute post gap and absolute full target sum, ≥50% full steering spike retention and ≥80% full DNg100 retention relative to intact on both histories. Report any sign reversal. If the combined intervention passes, test whether steering can still discriminate opposite perturbations before considering it useful. The short interval cannot establish long-term course correction.

## Results

All prefix and intervention checks passed. CB0564 alone failed the combined criterion. With all 12 weights zeroed, post-drive DNa02 changed from 56/6 and 61/15 to 32/31 and 33/32. The summed target changed from +18.4 and +19.0 to +0.2 and −0.2. The second sign flipped slightly. Full steering counts retained 100.8% and 101.6%, forward counts 104.8% and 85.2%. The second post-drive forward count alone fell from 54 to 28, a concern masked by the full interval. The intervention passes the short predeclared test only. The intact rows in the table are references.

[Six runs](phase2-a09-summary.csv) · [Sensory test](phase2-a10.md)
