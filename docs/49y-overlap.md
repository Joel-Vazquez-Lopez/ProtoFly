# 49y · What changes in the unrewarded input?

## Plan before analysis

Use saved training and test counts from 49w and 49x. No further model runs or tuning. For both consistent reward assignments, pool each test odour across the six side and seed pairs. Define shared KCs using training only, requiring ≥1 spike for each odour over all training presentations. Partition remaining cells into rewarded-only, omission-only and neither. These labels are used for attribution only.

Let W be each KC's absolute nonzero model synapse count onto the target MBONs (the common ×5 cancels), d the frozen fractional depression, A the baseline spike counts and B the post-expression counts. Compute baseline input W·A, direct loss (Wd)·A, and loss associated with changed KC activity W(1−d)·(A−B). Require the latter two terms to sum to W·A − W(1−d)·B within relative numerical tolerance 1e−10. Report each as a percentage of pooled baseline input, plus the observed MBON spike loss separately. A difference between input and output percentages cannot be interpreted as a causal decomposition of spikes.

Call shared KCs the dominant source of direct unrewarded loss if they contribute >50% of it. Call changed KC activity material if its absolute contribution is ≥2 percentage points of baseline input. Report the top five KCs by direct unrewarded loss per assignment. Classify control of shared-cell depression as the priority only if both assignments are shared-dominated. Do not select or exclude cells for training based on this analysis.
