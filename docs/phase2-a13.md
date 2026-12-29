# A13 · Trace the early DNg75 difference upstream

## Plan before analysis

Use the original A06 full spike histories. DNg75 was the first A06 candidate pair with unequal spike timing, although it did not pass the sustained precedence criterion. Trace every direct signed input to both DNg75 cells. Require A07-style exact spike replay on all four trains. At the first unequal tick report the leading side and top voltage contributions. Compare the earliest unequal input arrival with the first DNg75 mismatch and DNa02 mismatch. Identify the types in that arrival.

For sustained effects, omit each type with a nonzero signed arrival during the ten seconds, one at a time, keeping other spike trains fixed. Rank by minimum fractional reduction of absolute post-drive DNg75 gap across both seeds. Require ≥50% reduction and ≥50% retention of combined post-drive DNg75 spikes on each seed to flag a selective contributor. Report the top reduction even if it suppresses both cells. These tests are exploratory, conditioned on an early mismatch in the same histories. They do not prove a unique origin or change the A06 outcome.
