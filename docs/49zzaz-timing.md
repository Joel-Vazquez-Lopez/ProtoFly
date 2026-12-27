# 49zzaz · Can perfect timing close the PAM08 gap?

## Plan before analysis

Use only the 49zzay records. Calculate the peak of the exact 0.1 ms discrete response to one CB0114 event under the measured 1.65 mV connection and original 5 and 20 ms time constants. For each of the eight trials add the sum of individual peak responses to the maximum unmodified PAM08 voltage. This is a deliberately generous upper bound for retiming the same events, ignoring refractory spacing, finite observation time and all indirect changes. Verify against the continuous-time peak and actual recorded event convolution. Report the hypothetical minimum number of perfectly aligned events for strict threshold crossing relative to that baseline. This is not a proposed stimulus.

Rule out timing alone on the direct connection if the upper bound remains below −45 mV for all eight trials. Otherwise identify trials not excluded without claiming a spike. If ruled out, prioritize checking the full population of inputs to this PAM cell and whether other dopamine targets have stronger natural recruitment. No parameter tuning.

## Results

**Timing alone is insufficient in all eight trials.** A unit event at the measured weight gives a maximum voltage rise of 0.259856 mV after 9.2 ms of integration. Recorded direct peaks ranged from 0.260 to 0.281 mV. With one to four events per trial, even perfectly aligned direct responses could contribute at most 1.039426 mV. The closest upper bound remained 5.960574 mV short. The strict theoretical lower bound was 27 coincident events at the best original voltage. This ignores physical spacing and does not apply to other sources, recurrent changes or different weights.

[Per-trial bounds](49zzaz-bound.csv). Reproduce with `.venv/bin/python experiments/05_learning/49zzaz_timing.py` from the public 49zzay tables.
