# 49x · Does count-based memory change output spikes during walking drive?

## Conditional plan before running

If the [49w](49w-repeat.md) count rule and neural steering gates pass, test the count update in the movement-configured Brian2 brain. Regardless of physical replay results this is a spike test only. Keep the 49w mixture, diagnostic four-edge removal, ×5 KC scale, 50 Hz BPN drive, direct reward signal, spike-count rule, 100–1000 ms window and paired seeds fixed. No parameter tuning.

Train on the 49w baseline KC recordings for 49801–3, both source sides, assigning reward to DM1, DM4 or the alternating control. Express the learned factors only after training. Rerun baseline and the three frozen weight conditions on 49804–6, both sides and both odours. Require every baseline KC count and every 50 ms motor count to reproduce 49w before interpreting. The same test records were used to assess the proxy. This tests transfer from a proxy to simulated output on a fixed split, not independent generalisation.

Use 49n's output criteria. Each assignment must reduce pooled rewarded target spikes by ≥30%, change unrewarded spikes by <10% in absolute magnitude and reduce rewarded responses on ≥5/6 pairs. Require both control changes below 10%. Report per-side target means, DNa02 L−R and total DNg100. Report how often the matched assignment yields fewer MBON spikes than the opposite assignment. No learned approach or body test is implied. Three independent test seeds limit inference. The alternating control is correlated with side as in 49r.

If this fails, retain the original thresholds and separate the unresolved memory problem from the steering demonstration. Do not select another gain on these test seeds.

## Result · 26 December 2026

**Both reward assignments failed.** The rewarded response decreased on every pair. For each odour, the matched assignment produced fewer target MBON spikes than the opposite assignment in all six comparisons. Neither reached 30%. DM1 reward also reduced the unrewarded response beyond the allowed 10%. The alternating control passed.

| Reward condition | DM1 total | DM1 change | DM4 total | DM4 change | Gate |
|---|---:|---:|---:|---:|---|
| Baseline | 2,340 | — | 2,301 | — | Reference |
| DM1 | 1,837 | −21.50% | 2,016 | −12.39% | Fail on size and specificity |
| DM4 | 2,238 | −4.36% | 1,848 | −19.69% | Fail on size |
| Alternating | 2,243 | −4.15% | 2,152 | −6.48% | Pass |

A second calculation from the raw training counts reproduced every depression factor. The numbers of KCs with positive depression were 339, 198 and 240 in table order after baseline. All 12 baseline trials matched the saved 49w KC counts and four motor cells in every window. The count rule passed the input proxy in 49w but missed the spike threshold here. Use the actual spike test as the decision criterion.

### Source sides

Each entry is left source / right source, averaged over the three seeds. Steering is the within-trial left-minus-right spike difference and walking is the sum of both sides. The means retain the expected steering signs, but DM1 reward reduces the mean DM4 left-source steering signal from +45.67 to +9.33. These are descriptive motor counts. Only the baseline commands were tested in the physical body in 49w.

| Reward | Odour | Target MBONs | Steering | Walking |
|---|---|---:|---:|---:|
| baseline | DM1 | 367.67 / 412.33 | 72.33 / -59.00 | 102.67 / 65.67 |
| baseline | DM4 | 369.00 / 398.00 | 45.67 / -36.33 | 104.33 / 73.33 |
| DM1 | DM1 | 294.33 / 318.00 | 68.00 / -31.67 | 111.33 / 77.00 |
| DM1 | DM4 | 321.67 / 350.33 | 9.33 / -48.00 | 86.33 / 64.67 |
| DM4 | DM1 | 353.67 / 392.33 | 65.67 / -56.33 | 108.33 / 66.67 |
| DM4 | DM4 | 304.00 / 312.00 | 32.67 / -36.33 | 101.33 / 88.00 |
| control | DM1 | 350.33 / 397.33 | 64.67 / -55.00 | 110.33 / 68.67 |
| control | DM4 | 342.67 / 374.67 | 41.33 / -62.67 | 99.67 / 62.00 |

### Paired target spikes

Each entry is DM1 / DM4. Both sides use the same seed. No further gain or odour selection was performed on this split. Experiment 50 stays on hold.

| Seed and side | Baseline | DM1 reward | DM4 reward | Alternating |
|---|---:|---:|---:|---:|
| 49804 L | 376 / 369 | 295 / 317 | 361 / 310 | 350 / 349 |
| 49804 R | 419 / 396 | 317 / 354 | 379 / 312 | 405 / 368 |
| 49805 L | 373 / 355 | 303 / 315 | 352 / 291 | 345 / 343 |
| 49805 R | 403 / 410 | 330 / 319 | 378 / 307 | 371 / 376 |
| 49806 L | 354 / 383 | 285 / 333 | 348 / 311 | 356 / 336 |
| 49806 R | 415 / 388 | 307 / 378 | 420 / 317 | 416 / 380 |

### Reproduce

After [49w](49w-repeat.md), run the [expression test](../experiments/05_learning/49x_expression.py) in the brain environment. Each invocation starts a separate model.

```sh
for condition in baseline DM1 DM4 control report; do
  PYTHONPATH=src python experiments/05_learning/49x_expression.py "$condition"
done
```
