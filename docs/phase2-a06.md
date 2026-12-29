# A06 · Matched bilateral onset

## Plan before simulation

Keep the intact A01 network and default clock (0.1 ms). Run brain only since the A02 body gave no feedback. Start from rest. Use fresh seeds 620601 and 620602, 5 s of 50 Hz Bernoulli pulses per stream at the original 250 × 0.275 mV amplitude followed by 5 s without pulses. Within each BPN type pair targets by list position, with one independent stream per pair copied to both cells. Rotate the right list by one for the second seed. Type 3 has one left and three right targets. Leave the two unmatched right targets unstimulated but in the circuit. These are operational pairings, with no anatomical homology assumed. No odour, lesions, learning, decoder changes or body simulation. Use at most two workers.

Require 15 distinct pairs, exact bilateral pulse agreement at every tick, no late pulses, correct duration, and identical weights to A01. Record emitted spikes separately from pulses. Report BPN output, DNg100, DNa02 and the six leading A04 source pairs by target side (DNg75, CB0564, DNae005, DNa11, DNa06, LAL051). For sources multiply the left-minus-right spike difference by transmitter sign to orient toward left steering. For BPN use the 15 stimulated cells per side.

Report first unequal spike tick and first sustained positive divergence (three successive non-overlapping 50 ms bins with strictly positive oriented differences, timestamp at start of first bin). Report both halves separately for counts. Require DNa02 left > twice right and ≥50 left spikes in each half on each seed for persistent imbalance. Check positive summed clipped steering target separately. For a reproducible early candidate require sustained divergence starting strictly before DNa02 in both runs and positive oriented excess in both halves of each. Ties stay unresolved. Temporal order cannot establish causation. If bias persists, trace the earliest reproducible source's incoming events, or trace DNa02 directly if no source qualifies. Otherwise separate target subset from pulse matching.

## Results

Both runs passed all integrity and imbalance checks. All 30 stimulated cells received matched inputs. Stimulated BPN population output matched tick by tick, with 3,380 and 3,461 spikes per side from 3,735 and 3,815 pulses respectively. Neither group emitted spikes after withdrawal. The whole networks emitted 957,790 and 945,527 spikes in ten seconds.

| Seed | DNa02 driven L/R | After withdrawal L/R | First DNg75 mismatch | First DNa02 mismatch | Clipped target sum |
|---|---:|---:|---:|---:|---:|
| 620601 | 515 / 166 | 535 / 151 | 38.3 ms | 50.3 ms | +172.6 |
| 620602 | 540 / 142 | 540 / 137 | 20.4 ms | 28.7 ms | +186.2 |

DNg75 was first of six candidates to differ at a single tick on both seeds. Its sustained onset was 50 and 0 ms versus 50 and 50 ms for DNa02. No source met the strict earlier-on-both rule. This excludes unequal external pulses as a necessary condition in these runs. It leaves asymmetries elsewhere in the network open. No body turns were measured.

[All groups](phase2-a06-summary.csv) · [A07](phase2-a07.md)
