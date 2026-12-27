# 49zzao · Does changing side change the same decision?

## Plan before swapped observations

49zzam scored 10/10 DM1 left and 4/10 right in episodes 2–6. Compare all 40 decisions in that window, including all DM4 and all successes. For each rerun both sniffs with the same stored trace, order, neural seed and reset. Change only layout to its opposite. Use the original recorded scores for the original layout. Verify the right MBON reader to 1e-7 on both observations and verify unchanged memory. No walk or taste. Each history contributes five matched comparisons. Initial targets differ between histories.

Align each pair by physical target side. Require DM1 left accuracy at least four decisions higher than right out of 20, a higher left target margin in at least 14/20 pairs and positive mean left advantage in at least 3/4 DM1 histories. Report the same measures for DM4 and split by sample order. Label a side effect specific to DM1 only if the DM4 absolute accuracy difference is at most two and absolute mean margin difference smaller than DM1. Report how many original right-side misses were rescued and correct choices lost by the swap. Attribute the paired margin change to the fixed right coefficients, verify their sum, and report both right MBON07 cells and the right MBON02. Swapping both sources changes the alternative too. These selected histories cannot validate a correction. If the effect persists, prioritize independent balanced calibration with a DM4 safeguard.

## Results

The paired side criterion passed. All six original right-side DM1 misses became correct on the left. Three original left-side successes became misses on the right. All DM4 choices survived the swap.

| Target | Left first / second | Right first / second | Mean margin left / right | Higher on left |
|---|---|---|---|---|
| DM1 | 10/10 · 10/10 | 7/10 · 4/10 | +0.319 / +0.069 | 17/20 |
| DM4 | 10/10 · 10/10 | 10/10 · 10/10 | +0.733 / +0.499 | 16/20 |

Mean left advantage was positive in all four histories per target. The specificity rule technically passed because the DM4 mean shift (+0.234) was smaller than DM1 (+0.250). The difference was only 0.016. Both odours show similar positional sensitivity in the score. DM1 had much less room for a loss before the choice flipped. The clear difference is in accuracy.

| Right cell | Mean DM1 left minus right contribution | Mean DM4 left minus right contribution |
|---|---:|---:|
| MBON09 …946 | +0.173 | +0.176 |
| MBON09 …847 | +0.118 | +0.111 |
| MBON07 …363 | −0.008 | −0.044 |
| MBON07 …956 | −0.008 | +0.007 |
| MBON02 …340 | −0.001 | −0.004 |

The two MBON09 terms together exceeded the mean shift, with other terms partially offsetting them. This is arithmetic attribution to the supervised score. It does not show that removing these cells would help. Keep the reader fixed for 49zzap. Next, estimate the side dependence of the two terms on separate calibration histories and require held-out DM4 and reversal performance before changing the reader.

[Paired scores](49zzao-results.csv) · [Contributions](49zzao-contributions.csv) · [Swapped counts](49zzao-counts.npz). Run the [49zzam worker commands](49zzam-replication.md) with `--swap-layout` replacing `--replicate`, then `.venv/bin/python experiments/05_learning/49zzao_layout.py`.
