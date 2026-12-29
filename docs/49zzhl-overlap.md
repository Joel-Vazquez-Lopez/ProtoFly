# 49zzhl · Is timing the limiting factor at left PAM11?

## Plan before analysis

Reconstruct the signed candidate-plus-background voltage and the isolated frozen CB0631 contribution at left PAM11 from 49zzhk. Verify both original maxima per trial. Compare actual combined crossings to an optimistic upper bound adding the two separate maxima. Report individual peak times, absolute separation and lost voltage, separating zero-signal trials. Score the same six reward groups and 64 controls. If the bound fails ≥7/8 and ≥3/4 per initial reward in each group, relative timing alone between these two fixed waveforms cannot rescue the protocol.

Separately test the native background plus CB0631 with all candidate inhibition intact. Quantify the CB0631 terminal gain required for each contact by first-crossing algebra, for diagnosis only. Compare the minimum sufficient gain with and without the artificial candidate drive. Require zero false alarms and replay agreement. No live terminal gain or new fitted reader. If both require large changes, test a different representation of reward at the PAM inputs before any further gain manipulation.

## Results · even ideal alignment fails

Across 47 contacts with CB0631 output, median peak separation was 291.5 ms and median loss relative to alignment was 0.217 mV. Adding the maxima yielded 2/48 possible reward crossings versus 1/48 observed in the combined replay, with zero controls. Even the best A and B peaks remained below threshold at 6.885 and 6.939 mV.

With the earlier 21.88× upstream multiplier already in use, the CB0631 terminal alone required a further gain above 32.325543 with recorded background or above 6.875348 with artificial excitation-only candidate trains. Just above each bound the replay detected 46/48 with no control crossings. No control had a CB0631 spike, so the upper gain bound is infinite. These implausibly large interventions were diagnostic only. [49zzhm](49zzhm-integral.md) tests a count representation using unchanged weights.

Run experiments/05_learning/49zzhl_overlap.py. [Contacts](49zzhl-contacts.csv) · [Alignment](49zzhl-summary.csv) · [Gain limits](49zzhl-bounds.csv). Negative timing values mark absent signals.
