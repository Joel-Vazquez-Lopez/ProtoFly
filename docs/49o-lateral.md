# 49o · Can each training odour guide the walking model?

## Plan before running

49l used an intact brain with very little walking. The successful steering experiment 44 drove many olfactory cells together. Before asking the body to choose, test whether the specific DM1 and DM4 channels used for learning can each steer under the movement settings. This test is independent of 49n and has no reward or depression.

Start from the 49l baseline (hand-set KC → MBON scale ×5, first 38 sensory cells per odour). Add the four-edge DNge054 → DNg100 diagnostic lesion and 50 Hz BPN drive used in 44/46d. Replace uniform input by 100 Hz on the source side and 20 Hz on the other, swapping sides within each of six fresh seeds 49501–6. Hold all other external odour inputs at zero. Score 100–1000 ms, 18 windows per trial. Use the same initial-walking controller arithmetic as the [49l supplement](49l-controller.md), with hand-set drive, turn and filter. This is open loop and cannot establish actual movement.

For each odour require both source sides to have ≥50% of windows walking. Require mean DNa02 L−R positive for a left source and negative for a right source, left above right in ≥5/6 pairs, plus mean gated turns ≥+0.05 left and ≤−0.05 right. These are engineering thresholds. Report per-seed contrasts and side-specific means. A paired difference without the correct absolute signs indicates a directional bias. Both odours must pass before treating this specific sensory encoding as a candidate for closed-loop choice. A failure will motivate checking broad-input steering as a positive control before changing the readout.

## Result · 26 December 2026

**Both odours failed.** Walking was enabled in at least 97% of the windows. The mean steering signal was rightward on both source sides for each odour. DM1 produced a consistent relative shift, but the left-source response never crossed zero on average.

| Odour and source | DNa02 L | DNa02 R | DNg100 L | DNg100 R | Mean L−R | Walking | Gated turn |
|---|---:|---:|---:|---:|---:|---:|---:|
| DM1 L | 58.83 | 65.17 | 46.33 | 42.17 | −6.33 | 100.0% | −0.065 |
| DM1 R | 45.00 | 76.50 | 42.50 | 37.33 | −31.50 | 97.2% | −0.334 |
| DM4 L | 46.33 | 75.83 | 36.17 | 30.67 | −29.50 | 100.0% | −0.392 |
| DM4 R | 46.83 | 81.33 | 40.33 | 35.83 | −34.50 | 98.1% | −0.380 |

DNa02 L−R for left source minus right source in seed order was +20, +34, +38, +42, +4, +13 for DM1 (6/6 positive) and +6, +2, +10, −32, +31, +13 for DM4 (5/6). These relative differences alone do not ensure correct turns.

Run the [lateral test](../experiments/05_learning/49o_lateral.py) after [49l](49l-fresh.md) in the brain environment. Compare the [broad control](49p-broad.md) and [body replay](49s-body.md).

```sh
for condition in DM1 DM4 report; do
  PYTHONPATH=src python experiments/05_learning/49o_lateral.py "$condition"
done
```
