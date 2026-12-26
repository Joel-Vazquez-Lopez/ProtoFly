# 49z cell audit · Which targets express the change?

## Plan before examining held-out MBON output

Report the eligibility and held-out activations of each target in [49z](49z-context.md). Group each target's change by whether its incoming KC pattern enabled the gate. Pool baseline and conditional MBON counts over all 12 held-out trials per odour. Use the same target IDs, no new fitting. Independently check the vectorised eligibility and activation calculations against direct distances to the two training means. Verify all 924 balanced schedules and both fixed assignments. Require exact agreement on all binary decisions.

For each assignment reconcile the two groups' signed losses to the total and flag the eligible group as dominant if it accounts for more than half of a positive total loss. Check that trials with no change to any weight have identical full neuron counts and motor windows to baseline. If there is a discrepancy, suspend interpretation and investigate. Eligibility alone cannot establish causal attribution in the recurrent model. Preserve the originally specified protected-cell ablation criterion.

## Result · 26 December 2026

**Both reconciliations passed.** The 17 eligible targets lost 2,738 spikes under DM1 reward. The 13 remaining targets gained 213, giving a net loss of 2,525. Under DM4 reward the corresponding losses were 2,465 and −229, giving 2,236 net. Four MBON09 cells contributed 2,044 and 1,994 lost spikes, respectively. Left MBON21 gained 137 in each assignment.

Direct Euclidean distances reproduced the eligibility decisions for all targets and schedules. The fixed reward assignments used the same eligible targets. The three off-target activations under DM1 reward occurred in left MBON04, which had zero baseline output on these tests. Under DM4 reward, the same cell missed three rewarded trials. All 45 trial comparisons with no changed synapses reproduced every baseline neuron count and motor window. Zero change in the unrewarded MBON total does not imply perfect classification.

Each pair is test DM1 / test DM4. The last column compares baseline with the assignment matching that odour. Counts sum over both sides and all six test seeds. Negative losses indicate increases.

| Target | Root ID | Eligible | Gates DM1 reward | Gates DM4 reward | Baseline | Matched loss |
|---|---|---|---:|---:|---:|---:|
| MBON01 R | 720575940624117245 | no | 0 / 0 | 0 / 0 | 0 / 0 | -12 / -5 |
| MBON01 L | 720575940643309197 | yes | 12 / 0 | 0 / 12 | 0 / 0 | 0 / 0 |
| MBON02 L | 720575940624185095 | no | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| MBON02 R | 720575940617552340 | yes | 12 / 0 | 0 / 12 | 79 / 35 | 73 / 29 |
| MBON03 R | 720575940624590316 | no | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| MBON03 L | 720575940624694503 | no | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| MBON04 L | 720575940620464321 | yes | 12 / 3 | 0 / 9 | 0 / 0 | 0 / 0 |
| MBON04 R | 720575940628734376 | no | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| MBON05 R | 720575940630496374 | yes | 12 / 0 | 0 / 12 | 0 / 0 | 0 / 0 |
| MBON05 L | 720575940621164720 | yes | 12 / 0 | 0 / 12 | 242 / 218 | 204 / 160 |
| MBON06 L | 720575940638163428 | yes | 12 / 0 | 0 / 12 | 0 / 0 | 0 / 0 |
| MBON06 R | 720575940638028607 | yes | 12 / 0 | 0 / 12 | 0 / 0 | 0 / 0 |
| MBON07 L | 720575940652390134 | yes | 12 / 0 | 0 / 12 | 0 / 0 | 0 / 0 |
| MBON07 R | 720575940628783363 | yes | 12 / 0 | 0 / 12 | 281 / 198 | 235 / 153 |
| MBON07 L | 720575940617302365 | yes | 12 / 0 | 0 / 12 | 0 / 0 | 0 / 0 |
| MBON07 R | 720575940623381956 | yes | 12 / 0 | 0 / 12 | 221 / 168 | 182 / 129 |
| MBON09 L | 720575940629856515 | yes | 12 / 0 | 0 / 12 | 364 / 371 | 277 / 284 |
| MBON09 L | 720575940629422086 | yes | 12 / 0 | 0 / 12 | 456 / 433 | 352 / 331 |
| MBON09 R | 720575940610964946 | yes | 12 / 0 | 0 / 12 | 1116 / 1082 | 732 / 702 |
| MBON09 R | 720575940630864847 | yes | 12 / 0 | 0 / 12 | 1199 / 1168 | 683 / 677 |
| MBON21 L | 720575940620715224 | no | 0 / 0 | 0 / 0 | 0 / 0 | -137 / -137 |
| MBON21 R | 720575940621777391 | yes | 12 / 0 | 0 / 12 | 0 / 0 | 0 / 0 |
| MBON24 R | 720575940623464316 | no | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| MBON24 L | 720575940631177803 | yes | 12 / 0 | 0 / 12 | 0 / 0 | 0 / 0 |
| MBON26 L | 720575940629981440 | no | 0 / 0 | 0 / 0 | 528 / 496 | -30 / -57 |
| MBON26 R | 720575940607155890 | no | 0 / 0 | 0 / 0 | 218 / 197 | -30 / -24 |
| MBON27 R | 720575940618249797 | no | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| MBON27 L | 720575940622979277 | no | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| MBON29 R | 720575940643700640 | no | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| MBON29 L | 720575940614392999 | no | 0 / 0 | 0 / 0 | 3 / 0 | -4 / -6 |

Run the [audit](../experiments/05_learning/49z_cells.py) after the [49z whole-brain comparison](49z-context.md#reproduction).
