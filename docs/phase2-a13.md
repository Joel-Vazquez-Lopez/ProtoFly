# A13 · Trace the early DNg75 difference upstream

## Plan before analysis

Use the original A06 full spike histories. DNg75 was the first A06 candidate pair with unequal spike timing, although it did not pass the sustained precedence criterion. Trace every direct signed input to both DNg75 cells. Require A07-style exact spike replay on all four trains. At the first unequal tick report the leading side and top voltage contributions. Compare the earliest unequal input arrival with the first DNg75 mismatch and DNa02 mismatch. Identify the types in that arrival.

For sustained effects, omit each type with a nonzero signed arrival during the ten seconds, one at a time, keeping other spike trains fixed. Rank by minimum fractional reduction of absolute post-drive DNg75 gap across both seeds. Require ≥50% reduction and ≥50% retention of combined post-drive DNg75 spikes on each seed to flag a selective contributor. Report the top reduction even if it suppresses both cells. These tests are exploratory, conditioned on an early mismatch in the same histories. They do not prove a unique origin or change the A06 outcome.

## Results

All 3,015 DNg75 spikes replayed at their recorded ticks across 673 input edges. The earliest unequal arrival to DNg75 came from CL210_a on both histories. Times below are milliseconds from simulation start.

| Seed | Unequal DNg75 input | DNg75 first mismatch | DNa02 first mismatch | Lasting cumulative DNa02 left lead |
|---|---:|---:|---:|---:|
| 620601 | 3.8, left only | 38.3, left | 50.3, right | 78.3 |
| 620602 | 8.7, both with unequal weights | 20.4, right | 28.7, right | 55.0 |

At the first DNg75 mismatch CL210_a favoured left by 1.274 and 0.171 mV. CB0593 favoured right by 1.060 and 1.112 mV. Their largest positive contributions to the leading cell were 5.157 mV from CL210_a on seed 620601 and 5.021 mV from CB0593 on 620602. These timings describe one traced branch. They cannot establish the first asymmetric event anywhere in the brain.

Neither omission changed the post-drive DNg75 spike gap in isolated replay. Across 170 observed types none passed the selective reduction rule. CB0564 ranked first. Omitting its direct input left the left cell at 720 and 747 spikes, but increased the right cell from 3 to 161 and 4 to 146. This reduced the gap by 22.0% and 19.1%. CB0564 also directly influences DNa02 in A08, so the two effects cannot simply be added. A future recurrent test could separate these two routes.

[Timing](phase2-a13-summary.csv) · [Voltage contributions](phase2-a13-details.csv) · [All omissions](phase2-a13-effects.csv) · [Ranking](phase2-a13-rank.csv)
