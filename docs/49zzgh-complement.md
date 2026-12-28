# 49zzgh · Live complementary restriction

## Plan before simulation

Keep 49zzcs seeds, eight histories, resets, three branches, calibrated proxy and bilateral two-spike feedback. Invert the 49zzgg static plasticity mask. Only the complementary 18 MBONs (4,747 pairs) can change. Verify exact disjointness and complete coverage with 49zzgg, check baseline and updated weights every trial, and match the original first observations, decisions, neural samples and physical paths.

Apply the same gates as 49zzgg. Require upright ≥0.8, 156/156 taste classifications, ≥20/24 acquisition, ≥7/8 final stable and ≥7/8 omission returns, ≥14/16 late per arm, ≥12/16 jointly correct late triples with ≥6/8 per initial reward and ≥1 per history. Retention also requires ≥15/16 triples and ≥23/24 acquisition. Compare choices, contacts and first divergence against 49zzcs and 49zzgg. Decompose the first changed score into KC and MBON contributions. If the complement fails, distinguish feedback errors from altered decisions. If it passes, neither subset is uniquely necessary here. Either way, independent histories are required before generalization. No gain, stimulus or coefficient changes.

Run at most two low-priority workers on disjoint history blocks. Preserve existing archives and isolate new results.

## Results · complementary control failed

All 156 live trials finished. The 4,747 selected pairs and 10,788 frozen pairs were disjoint and exhaustive. Initial observations, outputs, choices and paths matched the unrestricted baseline in all eight histories. The flies remained upright (minimum 0.9085), reached the chosen source on every trial and classified taste correctly on 156/156 contacts. The old one-spike diagnostic would have made two errors. The model chose the designated source on 80/156 trials. Choices and contacts differed on 71/156 trials against each of 49zzcs and 49zzgg.

| Criterion | Observed | Required |
|---|---:|---:|
| Acquisition | 13/24 | ≥20 |
| Last stable | 6/8 | ≥7 |
| Return after omission | 3/8 | ≥7 |
| Late move / omit / stay | 6 / 8 / 9 of 16 | ≥14 each |
| Joint late triples | 1/16 | ≥12 |
| Initial DM1 / DM4 joint triples | 1 / 0 of 8 | ≥6 each |
| Histories with at least one joint success | 1/8 | 8/8 |

Retention failed. In archive order, history 0 episode 2 first differed in 326 KCs and 12 MBONs without a choice change. At episode 4 the baseline second-minus-first margin was +0.080284 (KC −0.035334, MBON +0.115617) versus −0.057322 (KC +0.009093, MBON −0.066415). The MBON term reversed direction despite a smaller opposing KC shift. [First choices across histories](49zzgi-divergence.md) localizes the change.

The two masks differ in edge count, weights and reader contributions. This comparison shows dependence on which connections can change in this protocol. It does not isolate a particular biological compartment or prove that a PAM cell delivered reinforcement. The fixed-count reference in 49zzgf missed the live failure.

Run both blocks as in [49zzgg](49zzgg-live.md), replacing `--restricted-targets` with `--complementary-targets`. Run 49zzgh_control.py after all eight histories finish. [Results](49zzgh-results.csv) · [Paths](49zzgh-paths.csv) · [Replay](49zzgh-replay.npz) · [Triples](49zzgh-triples.csv) · [Comparison](49zzgh-comparison.csv)
