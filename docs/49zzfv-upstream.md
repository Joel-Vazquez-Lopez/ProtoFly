# 49zzfv · Can excitation reach the silent positive sources?

## Plan before analysis

For the 377 eligible 49zzfu sources confirm zero spikes using the raw archives. Collect all incoming fixed edges from the corrected graph. Verify absence of plastic recipients. Use the same contact-start passive filter and effective timing as 49zzfs, separately for excitation alone and signed input. Calculate positive peaks, signed peaks and signed minima, with a direct recurrence check. Do not model resets after hypothetical crossings. Use all 112 contacts.

Partition by presence of excitatory edges, any arrival, positive-only crossing >7 mV and signed crossing >7 mV. Report distinct persistent PAM targets reached by each class. Require ≥7/8 LB3c crossings and ≥3/4 by initial reward in each cohort and each of A, B and full, with no control or omission crossing for a candidate. Report reliable nonselective crossings separately. Where positive but no signed crossing occurs, flag inhibition as a possible limitation. Where signed crossings occur despite silence, investigate the omitted starting state. Neither diagnostic is a live intervention. If no crossing is selective, trace the reach of the limiting classes before considering a model change.

## Results · no signed crossing

All 377 sources had positive edges and emitted zero spikes. Across 112 recordings, 94 received no effective excitation, 208 received some but never crossed from rest, and 75 crossed only when inhibitory arrivals were omitted. Those classes reached 36, 88 and 53 distinct persistent PAM targets respectively, with overlap. No signed replay crossed. Right hDeltaI came closest at 6.9764 mV above rest, 0.0236 mV short in its strongest trial.

48 sources crossed reliably under positive-only LB3c replay, but none rejected all controls. The direct recurrence reproduced both filters on the first trial. These model-dependent bounds do not establish that a disinhibition would be selective or that the contact starts at rest.

Run 49zzfv_upstream.py. The event index uses sorted unique presynaptic roots from the edge table. Peak arrays contain positive-only maxima, signed maxima and signed minima relative to rest. [Edges](49zzfv-edges.csv) · [Replay](49zzfv-replay.npz) · [Metrics](49zzfv-metrics.npz) · [Sources](49zzfv-sources.csv) · [Coverage](49zzfv-summary.csv)
