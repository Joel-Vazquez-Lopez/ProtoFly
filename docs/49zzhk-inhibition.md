# 49zzhk · Can partial inhibition select reward?

## Plan before analysis

For each of 49 cells calculate the full interval of retained inhibitory fractions from zero to one permitting a first crossing in every archived contact from rest. Linearity holds up to first crossing. With positive voltage E and inhibitory magnitude I the strict condition is E − f I > 7. Test a single constant f per cell, requiring ≥7/8 LB3c hits with ≥3/4 per initial reward across each of six groups, plus no detections on the 64 controls. Compare the most permissive zero-control boundary against the necessary reward upper boundary, verify endpoints against 49zzhi, and report the three necessary 49zzhj cells separately.

Independently reproduce the left PAM11 crossing with direct scalar recurrences including refractory and reset at every excited parent. Compare timing and peak within 1e-7 mV. As a separate diagnostic add only the frozen 49zzhf CB0631 train to the 49zzhj excitation-only candidate trains and signed background. Require the same gates on the combination. Report margins and timing for successes and failures. No retuning or live edits. If neither diagnostic passes, test whether excitation from active and hypothetical inputs overlaps in time with the CB0631 signal before modifying any weights.

## Results · no feasible fraction

None of the 49 cells met both criteria. For left DPM, rejecting controls required retaining at least 0.17905 of inhibition while reliable detection required less than 0.10657. The corresponding bounds were 0.50359 and 0.27525 for right DPM and 0.69148 and 0.53616 for the contributing right KCab. At their zero-false-alarm limits these cells detected 3, 2 and 0 of 48 rewards.

The first independent recurrence check exposed integer truncation in the new verifier on an empty background event vector. Casting its accumulator to floating point restored agreement across all 112 contacts without changing the prior replay, criteria or thresholds. Trial 73 (co full LB3c, history 3) peaked at 7.000654 mV at 358.9 ms. Adding the frozen artificial CB0631 signal reached 7.011985 mV on that contact and gained no other crossing. [49zzhl](49zzhl-overlap.md) tests relative timing.

Run experiments/05_learning/49zzhk_inhibition.py. [Source intervals](49zzhk-sources.csv) · [Per-contact limits](49zzhk-limits.npz) · [Margins and times](49zzhk-contacts.csv) · [Summary](49zzhk-summary.csv)
