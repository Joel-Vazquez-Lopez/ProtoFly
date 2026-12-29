# A07 · What brings DNa02 to its first unequal spike?

## Plan before analysis

For both A06 histories, reconstruct every signed arrival to each DNa02 from A04 edges, A06 spikes and the 18-tick delay. Replay the two cells with exact linear updates, threshold, reset and refractory period. Require exact agreement on every output tick over 10 s before interpreting any removal. Report first unequal signed arrival, first unequal output side and timing. Rank source types by their signed contribution to the left-minus-right voltage at threshold evaluation on that tick, retaining inhibition and any prior resets. Require voltage reconstruction within 1e-8 mV.

At fixed upstream spikes, omit each contributing type separately and test the original leading side through that tick. Call a type necessary for timing only if the leading cell now fails to spike by the original deadline on both seeds. Rank reproducible positive contributors by minimum signed voltage gap across seeds. If one leads, trace the inputs of that type next. Replay tests timing in isolation, not causality in a recurrent brain.

## Results

The initial replay incorrectly accumulated incoming events during refractory steps. It failed the exact match (1,295 versus 1,050 spikes on the first left trace). Gating synaptic increments while refractory, as in the original model, reproduced every tick of all 2,726 DNa02 spikes. Only the corrected replay was used for interpretation.

The first unequal signed arrivals were at 40.1 and 22.2 ms. **Right** DNa02 led at 50.3 and 28.7 ms. Relative to rest the two cells were at 3.225 vs 7.016 and 5.767 vs 7.022 mV (threshold 7). The eventual left dominance must therefore be distinguished from the first mismatch. DNg75 favoured right by 1.645 and 0.251 mV at these deadlines. CB0244 was the leading reproducible left-favouring term (+0.325 and +0.268 mV), partially offsetting that advantage.

Six individual omissions delayed the right spike on both histories. These were CB0244, DNde003, PPM1205, VES005, DNa11 and DNg75. Even small contributions matter for a deadline barely over threshold. This does not imply six independent causes of the later bias.

[Summary](phase2-a07-summary.csv) · [Contributions](phase2-a07-details.csv) · [Ranking](phase2-a07-rank.csv)
