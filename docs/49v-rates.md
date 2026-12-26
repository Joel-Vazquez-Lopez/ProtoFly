# 49v · Does a spike-count trace preserve identity in the strong blend?

## Plan before analysis

49t met both neural steering gates but lost specificity under the 10-point input criterion. The binary rule treats a cell that fires once like one that fires many times. Test one rate-sensitive alternative, keeping the 49r and 49t recordings, exact training order, splits, input proxy and reward assignments. This exploratory comparison reuses outcomes already seen. A pass would require independent replication before selecting this rule for a brain simulation.

For each KC sum spikes on rewarded trials (R) and on omission trials (U). Let x = max(R−U, 0) / (R+U+1), then apply depression fraction 1−exp(−3x). Both sums can be maintained locally with the same direct reward bit. The pseudocount of one, gain three, linear exponent and delayed expression are hand-set. This changes normalisation and curvature along with the activity representation, so a difference cannot be attributed to spike counts alone.

Apply the original [49r](49r-mixture.md) thresholds unchanged, including a mean rewarded gap ≥10 points and 6/6 positive pairs per assignment. Also require the [49u](49u-controls.md) worst balanced gap <5 points, margin ≥5 points and positive consistent gaps on each side. Report average input removal for both odours under both assignments, the held-out gaps and all balanced controls. Require all checks on 49t for recovery. No new sensory settings, reward labels at test, weight sweep or claim of learned behaviour.

## Result · 26 December 2026

**The count rule passed the input proxy on both datasets.** The stronger mixture now cleared the 10-point threshold in both directions. The mean removal on unrewarded DM4 was also higher with this rule (10.45% for 49t versus 0.94% with the binary update). An input difference alone cannot establish that the unrewarded MBON spike response stays within 10%.

| Dataset | Reward | DM1 removed | DM4 removed | Gap (points) | Paired gaps in test order |
|---|---|---:|---:|---:|---|
| 49r | DM1 | 37.37% | 12.48% | 24.88 | 27.57, 20.97, 26.97, 22.06, 27.43, 24.29 |
| 49r | DM4 | 3.06% | 26.95% | 23.90 | 24.07, 22.22, 24.98, 23.49, 24.74, 23.88 |
| 49t | DM1 | 22.70% | 10.45% | 12.25 | 14.96, 11.02, 11.55, 11.89, 11.69, 12.38 |
| 49t | DM4 | 2.47% | 16.18% | 13.71 | 13.02, 14.51, 13.66, 14.54, 13.44, 13.09 |

Worst absolute balanced gaps were 4.56 (49r) and 1.04 (49t), with margins of 19.34 and 11.20 points. Each schedule lists the training pairs that rewarded DM1 in the same order as [49u](49u-controls.md). Run `python experiments/05_learning/49v_rates.py` for the [analysis](../experiments/05_learning/49v_rates.py). The fresh test is [49w](49w-repeat.md).

| DM1 reward pairs | 49r absolute gap | 49t absolute gap |
|---|---:|---:|
| 1, 2, 3 | 0.080 | 0.439 |
| 1, 2, 4 | 1.561 | 1.044 |
| 1, 2, 5 | 2.638 | 0.206 |
| 1, 2, 6 | 1.040 | 0.601 |
| 1, 3, 4 | 0.593 | 0.361 |
| 1, 3, 5 | 4.562 | 0.771 |
| 1, 3, 6 | 1.171 | 0.587 |
| 1, 4, 5 | 2.187 | 0.413 |
| 1, 4, 6 | 1.520 | 0.861 |
| 1, 5, 6 | 4.021 | 0.014 |
| 2, 3, 4 | 1.119 | 0.196 |
| 2, 3, 5 | 1.822 | 0.550 |
| 2, 3, 6 | 0.824 | 0.100 |
| 2, 4, 5 | 0.061 | 0.495 |
| 2, 4, 6 | 0.669 | 0.643 |
| 2, 5, 6 | 0.684 | 0.312 |
| 3, 4, 5 | 1.330 | 0.950 |
| 3, 4, 6 | 1.212 | 0.554 |
| 3, 5, 6 | 3.050 | 0.907 |
| 4, 5, 6 | 0.416 | 0.151 |
