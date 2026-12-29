# 49zzgw · Which PAM cells can reach the right MBON07 pair?

## Plan before analysis

Intersect the two 49zzgt targets with the 49zzfy raw and signed edges and 49zzfs activity. Report every direct PAM partner by side, transmitter label, signed strength, number of plastic KCs also contacted by that PAM, input arrival, replay threshold crossing and firing across the seven contact groups. Check totals against 49zzgb for each target. Count distinct plastic pairs with a common PAM at both ends, including active and selective coverage separately.

Require at least one nonzero direct source with 49zzfs selective firing for each target before considering direct spike feedback. A shared source must independently meet both requirements. If none qualifies, locate the first missing stage for the strongest common nonzero source by minimum synapse count to the two targets (break ties by ascending root), or the strongest per target if disjoint. Do not equate wiring with synaptic modulation.

## Results · no direct partner fired

| Right MBON07 root | Plastic pairs | Direct PAM partners | Common PAM at both ends of a plastic pair | Active coverage |
|---|---:|---:|---:|---:|
| 720575940623381956 | 682 | 17 | 47 pairs | 0 |
| 720575940628783363 | 673 | 15 | 6 pairs | 0 |

All 15 partners of the second cell also contacted the first. All direct links had positive modeled weights. None of the 17 distinct PAM cells fired in any of the 112 archived taste contacts. Direct spike feedback therefore failed for both targets.

Right PAM11 (720575940634953079) had 53 and 47 synapses onto the respective targets and no direct contact with their plastic KCs. Positive input arrived on 45/48 LB3c and 61/64 control trials. The isolated excitatory replay never crossed threshold. [49zzgx](49zzgx-arrivals.md) traces this source.

Run experiments/05_learning/49zzgw_pam.py. [Partners and stages](49zzgw-partners.csv) · [Coverage](49zzgw-summary.csv)
