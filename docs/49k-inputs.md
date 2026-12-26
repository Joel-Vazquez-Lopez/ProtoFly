# 49k · Does the sensory sample favour one side?

## Plan and pass criteria, written before checking the inputs

49j showed a right-heavy MBON loss. Before interpreting the asymmetry, audit 49h's hand-set choice of the first 38 annotated bilateral olfactory neurons per odour sorted by root ID. Compare left and right counts against all eligible cells by odour, then compare the summed absolute nonzero outgoing model weights of those selected sensory neurons by source side. The latter is a structural proxy only. Report target MBON baseline and post-deletion spikes by side for both odours and the fractional loss on each side.

Call the input sample balanced only if each side supplies 40–60% of cells and 40–60% of outgoing absolute weight for both odours. Flag a side difference in fractional DM1 loss if the absolute gap is at least 10 percentage points using pooled A and B counts. These are descriptive thresholds set by hand. If sampling fails, prioritise a balanced input replication. Otherwise check stability across seeds before interpreting a sided effect. No new simulation or parameter fitting.

## Result · 26 December 2026

**Both odours passed the balance check.** The DM1 side difference in fractional loss exceeded the 10-point threshold. The left lost 41.75% of baseline spikes and the right lost 29.01%, a 12.74-point gap. The right contributed more lost spikes in absolute terms because it started with 748 of 942 spikes (79.4%). The right also supplied 716 of 872 baseline DM4 spikes (82.1%).

| Odour and side | Eligible | Selected | Cell share | Outgoing magnitude | Weight share | Target spikes A → B | Change |
|---|---:|---:|---:|---:|---:|---:|---:|
| DM1 L | 35 | 16 | 42.1% | 2,255 | 59.4% | 194 → 113 | −41.75% |
| DM1 R | 33 | 22 | 57.9% | 1,542 | 40.6% | 748 → 531 | −29.01% |
| DM4 L | 20 | 19 | 50.0% | 3,081 | 51.7% | 156 → 165 | +5.77% |
| DM4 R | 20 | 19 | 50.0% | 2,877 | 48.3% | 716 → 721 | +0.70% |

Outgoing magnitude is measured in absolute synapse counts after applying the model signs, before the common voltage factor. Spikes are totals over three paired trials. Side refers separately to the sensory source and the MBON cell annotation. These populations need not be connected ipsilaterally.

DM1 left supplied fewer cells but more structural weight and came close to the 60% cutoff. This coarse check cannot exclude an effect of the specific cells sampled, actual firing differences or model asymmetry. A useful next test is to hold the selected deletion fixed and repeat the left–right steering measurement on new seeds. The body uses a left-minus-right signal, and the 49j difference changed sign across trials.

Run `python experiments/05_learning/49k_inputs.py` after the [49j replay](49j-activity.md#reproduction). The [audit](../experiments/05_learning/49k_inputs.py) uses the saved counts and annotations without simulating more trials.
