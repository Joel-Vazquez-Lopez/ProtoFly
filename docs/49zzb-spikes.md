# 49zzb · Can spike counts alone identify the rewarded sample?

## Plan before analysis

Remove the reference drive calculation from the choice path. Use only spike counts over each final 900 ms sample. Do not expose synaptic weights, previous traces, sugar, odour, seed, side or assignment to the decision function. The learner will still scale its actual synapses as in 49zza. Test three decision scores on existing half-strength data.

1. Negative total spikes of the 30 target MBONs.
2. Negative total divided by total spikes of the 5,068 connected KCs, denominator at least one.
3. Linear ridge readout on the 30 individual MBON counts. Fit only on the six 49za seeds, using both assignment records, both sides and both odours. Standardise by training mean and population SD floored at 1. Regress ±1 match with penalty 10 on summed squared error. This is a supervised calibration, trained on a different depression rule. It has no weight access at inference.

Evaluate each on 49zl far and 49zq far (20 seed pairs total), pairing DM1 left with DM4 right and vice versa under both reward assignments. Higher score wins. Count exact ties as failures. Require ≥68/80 correct, ≥16/20 per layout × assignment, and ≥14/20 paired correct switches in each layout. Report both cohorts and unmodified baseline side/identity preference. Rank qualifying rules by worst cell, then overall, then listed order. If none qualify, retain the best for a diagnostic only. This screen tests a prior rule. It cannot establish transfer to the live encounter task. Lock scores and candidate before the live plan.

## Results

All three passed. Counts are DM1 reward for layouts 0 and 1, then DM4 reward for layouts 0 and 1. Each cell has 20 trials. Layout 0 has DM1 on the left.

| Model | Four cells | Total | 49zl / 49zq | Paired switches | Baseline DM1 / left out of 40 |
|---|---|---:|---|---|---|
| Total | 20, 18, 20, 20 | 78 | 39 / 39 | 20, 18 | 8 / 26 |
| Ratio | 20, 19, 20, 17 | 76 | 37 / 39 | 20, 17 | 20 / 8 |
| Ridge | 20, 19, 20, 19 | 78 | 39 / 39 | 20, 18 | 10 / 20 |

Ridge won on its worst cell. The [frozen coefficients](49zzb-model.csv) omit the constant intercept because it cancels in paired comparisons. [Trial margins](49zzb-screen.csv) give DM1 minus DM4. No baseline ties. The preference for DM4 without learning is a concern. Run `.venv/bin/python experiments/05_learning/49zzb_spikes.py` from the repository root.
