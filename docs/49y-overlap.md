# 49y · What changes in the unrewarded input?

## Plan before analysis

Use saved training and test counts from 49w and 49x. No further model runs or tuning. For both consistent reward assignments, pool each test odour across the six side and seed pairs. Define shared KCs using training only, requiring ≥1 spike for each odour over all training presentations. Partition remaining cells into rewarded-only, omission-only and neither. These labels are used for attribution only.

Let W be each KC's absolute nonzero model synapse count onto the target MBONs (the common ×5 cancels), d the frozen fractional depression, A the baseline spike counts and B the post-expression counts. Compute baseline input W·A, direct loss (Wd)·A, and loss associated with changed KC activity W(1−d)·(A−B). Require the latter two terms to sum to W·A − W(1−d)·B within relative numerical tolerance 1e−10. Report each as a percentage of pooled baseline input, plus the observed MBON spike loss separately. A difference between input and output percentages cannot be interpreted as a causal decomposition of spikes.

Call shared KCs the dominant source of direct unrewarded loss if they contribute >50% of it. Call changed KC activity material if its absolute contribution is ≥2 percentage points of baseline input. Report the top five KCs by direct unrewarded loss per assignment. Classify control of shared-cell depression as the priority only if both assignments are shared-dominated. Do not select or exclude cells for training based on this analysis.

## Result · 26 December 2026

**Shared cells dominated the direct loss for the unrewarded odour in both directions.** They accounted for 98.47% when DM1 earned reward and 99.15% when DM4 earned reward. During training 398 KCs fired for both odours, 102 only for DM1, 79 only for DM4 and 4,598 for neither. The latter two categories relative to reward (omission-only and neither) have zero depression by construction.

Shared cells also supplied most of the intended direct loss (17.209 of 21.101 points for DM1 and 10.682 of 17.793 for DM4). Simply protecting every shared cell would sacrifice much of the rewarded change. Future rules need to preserve information about differences in activity within this population. These labels should remain analysis-only.

All four input identities reconciled. Only the DM1 response after DM1 reward met the material activity threshold, offsetting 2.046 points of direct input loss. For unrewarded DM4 the added loss of 1.998 points fell just below the cutoff. The small gap to the threshold warrants caution. The input columns use pooled denominators, unlike 49w's average across trial fractions. Positive values mean less input or fewer spikes.

| Reward | Odour | Shared direct | Reward-only direct | Direct total | Activity contribution | Net input loss (%) | MBON loss (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| DM1 | DM1 | 17.209 | 3.892 | 21.101 | -2.046 | 19.054 | 21.50 |
| DM1 | DM4 | 8.236 | 0.128 | 8.364 | +1.998 | 10.362 | 12.39 |
| DM4 | DM1 | 3.762 | 0.032 | 3.794 | +1.975 | 5.769 | 4.36 |
| DM4 | DM4 | 10.682 | 7.111 | 17.793 | +1.482 | 19.275 | 19.69 |

### Largest direct contributions on unrewarded tests

All ten cells fired for both odours in training. Each contribution is in percentage points of total baseline input for the unrewarded odour.

| Reward | KC root ID | Training spikes rewarded / omission | Unrewarded baseline spikes | Depression fraction | Contribution |
|---|---|---:|---:|---:|---:|
| DM1 | 720575940606967730 | 261 / 110 | 117 | 0.704 | 0.466 |
| DM1 | 720575940614887830 | 207 / 80 | 92 | 0.734 | 0.438 |
| DM1 | 720575940626663440 | 233 / 176 | 180 | 0.341 | 0.321 |
| DM1 | 720575940613532831 | 182 / 99 | 110 | 0.586 | 0.297 |
| DM1 | 720575940631553164 | 173 / 31 | 45 | 0.875 | 0.214 |
| DM4 | 720575940622594601 | 138 / 43 | 43 | 0.791 | 0.305 |
| DM4 | 720575940621650303 | 160 / 97 | 107 | 0.519 | 0.302 |
| DM4 | 720575940635150990 | 103 / 47 | 48 | 0.671 | 0.175 |
| DM4 | 720575940619055969 | 207 / 77 | 81 | 0.745 | 0.164 |
| DM4 | 720575940634920543 | 166 / 50 | 41 | 0.799 | 0.150 |

Run `python experiments/05_learning/49y_overlap.py` after [49x](49x-expression.md) to reproduce the [accounting](../experiments/05_learning/49y_overlap.py). No additional simulations were run.
