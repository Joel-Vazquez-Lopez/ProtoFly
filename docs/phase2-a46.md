# A46 · Separate local from projection-neuron adaptation

## Plan before simulation

A41 reproduced A39 with adaptation on 1,114 central neurons, while A45 degraded weak steering. Return to the unmodified motor circuit. Compare two disjoint versions of the frozen adaptation rule (0.25 mV per spike, one-second decay), one on the 429 antennal lobe local neurons (ALLN) only and one on the 685 antennal lobe projection neurons (ALPN) only. No receptor, motor or other adaptation. Run all eight A39 seeds in both A39 and A42 cue sequences under each scope, 32 histories. Preserve paired inputs, check exact pulse delivery, intact weights, population membership and seven-second duration. Use two low-priority workers at most. Save every outcome. No calibration to the results.

Compare each scope with the same untreated A39 histories and the adapted A39/A42 references using all six A45 criteria unchanged. Require all 16 timely restarts after stopping, ≥6/8 histories with robust recovery and correct strong signs in both sequences, ≥3/4 A39 strict passes in each original order, ≥8/16 paired weak slots correct in both directions, and ≥75% aggregate A39/A42 strong contrast. Also report pre-odour walking, last-second DNge054, DNbe003, DNg100 and strong-epoch walking windows. Call a population sufficient for timely recovery on this panel only with 16/16 timed restarts after true stops. Keep recovery and directional criteria separate. If both candidates pass, prioritize better paired weak accuracy and then smaller scope. A pass requires independent confirmation. No default changes.

## Results

Neither population alone passed. Timely recovery includes pre-cue walking and a confirmed stop. Final walking below is counted separately regardless of restart latency.

| Adaptation | Timely | ≥16 final windows | Both strong signs | Weak slots | Contrast retained |
|---|---:|---:|---:|---:|---:|
| ALLN | 1/16 | 9/16 | 15/16 | 9/16 | 95.5% |
| ALPN | 13/16 | 0/16 | 16/16 | 6/16 | 115.7% |

Both had zero strict passes in either original order and zero histories passing both sequences. Each had just 25/320 walking windows during strong cues. Pre-cue walking ranged from 10–20 windows for ALLN and 15–20 for ALPN. Median final-second spike totals for DNge054, DNbe003 and DNg100 respectively were 0.5, 27.5 and 66.5 for ALLN and 38, 11.5 and 11.5 for ALPN. ALPN alone often produced a brief restart with persistent DNge054 activity. ALLN alone sometimes supported late sustained walking. These observations motivate testing their interaction, without assigning either population an exclusive function.

All 32 archives passed input and population checks. The independent recount matched timing, commands and paired weak scores. Run populations.py for each seed 639001–639008 then populations.py score in the [recovery environment](recovery.md).

[Every run](phase2-a46-summary.csv) · [Decision table](phase2-a46-gates.csv) · [Next test](phase2-a47.md)
