# A07 · What brings DNa02 to its first unequal spike?

## Plan before analysis

For both A06 histories, reconstruct every signed arrival to each DNa02 from A04 edges, A06 spikes and the 18-tick delay. Replay the two cells with exact linear updates, threshold, reset and refractory period. Require exact agreement on every output tick over 10 s before interpreting any removal. Report first unequal signed arrival, first unequal output side and timing. Rank source types by their signed contribution to the left-minus-right voltage at threshold evaluation on that tick, retaining inhibition and any prior resets. Require voltage reconstruction within 1e-8 mV.

At fixed upstream spikes, omit each contributing type separately and test the original leading side through that tick. Call a type necessary for timing only if the leading cell now fails to spike by the original deadline on both seeds. Rank reproducible positive contributors by minimum signed voltage gap across seeds. If one leads, trace the inputs of that type next. Replay tests timing in isolation, not causality in a recurrent brain.
