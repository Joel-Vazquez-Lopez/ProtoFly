# 49z · Can the same KC carry a different effect in different contexts?

## Plan and gates before running

[49y](49y-overlap.md) found that shared Kenyon cells (KCs) supplied most of the intended loss and over 98% of direct interference. A constant gain on a KC changes both responses whenever it fires. Test a conditional gain at each mushroom body output neuron (MBON). Each target can use only its own existing nonzero KC afferents. Preserve the anatomical connectivity and reward history. Do not select KCs by odour, give the rule odour or side labels at test, or use future spikes.

### Fixed experiment

Use the [49w](49w-repeat.md) movement configuration with new paired seeds 49901–12. Record both odours on both sides. Retain the 50/10 Hz common and 100/20 Hz identity stimulus, 50 Hz BPN drive, four disabled DNge054 → DNg100 connections and ×5 KC → target scale. Count 100–1000 ms, with a 100–300 ms observation interval followed by 300–1000 ms expression. Verify the baseline setup against both odours on seed 49804 and both sides using every saved KC count and motor window. Stop on any mismatch.

Train on 49901–6 (12 pairs ordered by seed then left/right), freeze and evaluate on 49907–12. Each pair presents both odours, with a directly supplied reward bit. Test DM1 rewarded, DM4 rewarded and a balanced schedule reversing the assignment each seed (DM1 rewarded on odd training seeds). Test all 924 six-of-twelve balanced assignments in the input analysis. Exclude no cells or seeds based on outcome. Count side pairs as dependent.

### Hand-set rule

For each MBON use the vector of square roots of its presynaptic KC counts in the observation interval. Normalise each vector to unit Euclidean length (silence stays zero). Learn the mean vector for rewarded observations and the mean for omissions. A target enables memory only if both classes have nonzero means and the nearer mean correctly classifies every training observation in leave-one-seed-out validation. Each fold excludes both sides and both odours for one seed. Ties fail. Refit means on all training observations. On a new trial activate only if the observation is nonzero and strictly nearer the reward mean. Reduce existing weights from previously reward-active KCs at that target by 80% for the following 700 ms. Define reward-active as at least one spike in the full scored interval of any rewarded training trial. No weight reaches zero.

This is an engineered local pattern detector with trial timing, stored training examples for validation, fixed strength and direct reward. It is not a measured biological mechanism. No extra motor commands or new network edges. The rule must earn a comparison against the same split's [49x](49x-expression.md) unconditional count update (normalise by total counts plus one and use gain 3, unchanged over the full 900 ms).

### Primary gates

1. **Input accounting.** Use saved baseline spike counts × absolute target synapse counts, pooled over seeds and sides for each odour. Conditional reductions apply to the late interval only. Define shared KCs for analysis by nonzero training activity for both odours. For each assignment require at least 100% of the comparator's rewarded shared-cell loss, at least as much total rewarded loss, at most half the absolute unrewarded loss and <5% total unrewarded loss. Require a larger rewarded than unrewarded fractional loss on both sides and all 12 held-out pairs. Require each balanced schedule to change either odour by <10%. Report all failures.
2. **Brian2.** If the input test passes, express the rule in the brain and rerun the count comparator on the same held-out pairs. Use the actual prefix from each simulation and verify it against baseline before changing weights. For both assignments require rewarded MBON drop ≥30%, absolute unrewarded change <10%, lower rewarded spikes on ≥10/12 pairs, at least as much rewarded reduction as the comparator and at most half its absolute unrewarded change. Require <10% absolute changes in both balanced-control responses. Report matched effects by side, walking and steering. The 900 ms denominator stays fixed. An input pass alone is insufficient.
3. **Contribution check.** If the brain gate passes, replay the conditional rule with shared inputs protected from depression (analysis-only ablation using training labels). Require a smaller rewarded spike reduction by ≥5 percentage points in each assignment to conclude shared changes contributed materially in the model. An ablation does not define the learning rule.

If a gate fails, isolate its cause before any new design. Do not tune on test seeds. Even a pass is a controlled memory demonstration, not learned navigation. Keep experiment 50 on hold pending movement and learning integration.

## Input result · 26 December 2026

**Passed in both reward directions.** All four reference conditions reproduced the 49w KC counts and every 50 ms motor window. The 12 new seeds produced 48 baseline recordings. The training half contained 415 shared KCs. The model contained 15,535 nonzero KC → target connections.

Shares below use the full baseline input for the indicated odour as denominator. The shared columns are contributions to those totals. These are spike-weight products, not changes in MBON spikes.

| Reward | Rule | Rewarded loss | From shared KCs | Unrewarded loss | From shared KCs |
|---|---|---:|---:|---:|---:|
| DM1 | 49x counts | 21.352% | 17.440% | 8.698% | 8.637% |
| DM1 | 49z local | 59.401% | 56.774% | 0.082% | 0.082% |
| DM4 | 49x counts | 16.366% | 10.427% | 3.005% | 2.941% |
| DM4 | 49z local | 58.699% | 54.997% | 0.000% | 0.000% |

Seventeen of the 30 MBONs qualified in each assignment. Of 204 possible target activations per odour (17 targets × 12 tests), DM1 reward activated the rule 204 times for DM1 and three times for DM4. DM4 reward activated it 201 times for DM4 and zero times for DM1. All 924 balanced schedules produced zero estimated loss for both odours. The strict training validation can disable a target entirely under inconsistent reward, so a zero control is partly a property of the decision rule.

| Held-out seed | DM1 reward gap L / R (points) | DM4 reward gap L / R (points) |
|---|---:|---:|
| 49907 | 56.00 / 61.05 | 59.01 / 59.04 |
| 49908 | 58.14 / 61.41 | 56.99 / 59.25 |
| 49909 | 57.34 / 61.19 | 57.10 / 59.98 |
| 49910 | 57.85 / 60.99 | 55.69 / 60.70 |
| 49911 | 57.70 / 60.43 | 57.77 / 60.01 |
| 49912 | 58.35 / 60.66 | 57.82 / 60.43 |

The [body check](49z-body.md) has its own criteria. All 49z results are for hand-set trial times, an artificial reward bit and one fixed model.

## Whole-brain result · 26 December 2026

**Both assignments passed the spike and contribution criteria.** A fixed depression factor on each KC reduced both responses. Conditioning the gain on the activity of the target's own KC inputs kept the response to the unrewarded odour at baseline on every held-out trial, while the rewarded response fell in all 12 trials per assignment.

![Comparison of MBON spike reductions under fixed, conditional and protected weights](49z-output.png)

| Reward | Rule | Rewarded drop | Unrewarded change | Rewarded trials lower |
|---|---|---:|---:|---:|
| DM1 | 49x count | 20.80% | −8.43% | 12/12 |
| DM1 | 49z conditional | **53.64%** | 0.00% | 12/12 |
| DM4 | 49x count | 14.11% | −2.42% | 12/12 |
| DM4 | 49z conditional | **51.21%** | 0.00% | 12/12 |

The control produced zero change to either odour. We simulated all 120 test-condition trials in full, including zero-change conditions, in addition to the 48 baseline recordings. The held-out sample comprises six independent seeds with two source sides per seed. The conditional rule uses more information and computation than the count rule, including trial timing, stored training patterns and offline validation. This is an engineering result. It does not show that the biological circuit implements these operations.

### How much did shared cells contribute?

Keeping shared weights at baseline while leaving the detector intact reduced the DM1 effect to **5.10%** and the DM4 effect to **2.22%**. The differences were **48.54 and 48.99 percentage points**, respectively, against a minimum of five. These 48 additional trials isolate the role of changing shared weights under this algorithm. The detector still sees shared activity in the protected condition. There was no selection of shared or exclusive cells in the main learning rule.

The [cell audit](49z-cells.md) identifies the affected targets. The [body test](49z-body.md) failed to show reliable reward-directed turning. The [intensity test](49za-transfer.md) checks a different sensory condition with the same memory.

### Readouts by source side

Mean spikes per 900 ms. Each entry is left source / right source. Steering is DNa02 left minus right, walking is DNg100 total. The suffix names the odour receiving reward.

| Rule and reward | Test | Target MBON | Steering | Walking |
|---|---|---:|---:|---:|
| baseline | DM1 | 381.67 / 402.83 | 75.50 / -60.50 | 111.00 / 70.67 |
| baseline | DM4 | 353.17 / 374.50 | 36.50 / -50.50 | 97.17 / 62.00 |
| count_DM1 | DM1 | 298.67 / 322.67 | 68.50 / -44.17 | 102.67 / 69.33 |
| count_DM1 | DM4 | 326.33 / 340.00 | 36.83 / -45.67 | 97.00 / 69.33 |
| count_DM4 | DM1 | 376.17 / 389.33 | 64.67 / -54.33 | 111.50 / 70.33 |
| count_DM4 | DM4 | 304.17 / 320.83 | 55.50 / -60.83 | 99.33 / 67.50 |
| local_DM1 | DM1 | 175.83 / 187.83 | 68.83 / -58.50 | 99.83 / 64.00 |
| local_DM1 | DM4 | 353.17 / 374.50 | 36.50 / -50.50 | 97.17 / 62.00 |
| local_DM4 | DM1 | 381.67 / 402.83 | 75.50 / -60.50 | 111.00 / 70.67 |
| local_DM4 | DM4 | 165.83 / 189.17 | 55.83 / -45.17 | 101.67 / 61.00 |
| local_control | DM1 | 381.67 / 402.83 | 75.50 / -60.50 | 111.00 / 70.67 |
| local_control | DM4 | 353.17 / 374.50 | 36.50 / -50.50 | 97.17 / 62.00 |
| protect_DM1 | DM1 | 360.00 / 384.50 | 70.17 / -56.00 | 107.67 / 68.67 |
| protect_DM1 | DM4 | 353.17 / 374.50 | 36.50 / -50.50 | 97.17 / 62.00 |
| protect_DM4 | DM1 | 381.67 / 402.83 | 75.50 / -60.50 | 111.00 / 70.67 |
| protect_DM4 | DM4 | 348.50 / 363.00 | 33.83 / -48.50 | 99.33 / 64.83 |

### Paired target spikes

Each entry is DM1 / DM4. Protected runs use the same local gate with the shared-cell update disabled.

| Seed | Baseline | Count DM1 | Count DM4 | Local DM1 | Local DM4 | Control | Protected DM1 | Protected DM4 |
|---|---|---|---|---|---|---|---|---|
| 49907 L | 369 / 362 | 302 / 334 | 391 / 296 | 172 / 362 | 369 / 171 | 369 / 362 | 350 / 362 | 369 / 326 |
| 49907 R | 413 / 354 | 320 / 361 | 390 / 325 | 190 / 354 | 413 / 188 | 413 / 354 | 374 / 354 | 413 / 354 |
| 49908 L | 366 / 357 | 309 / 332 | 376 / 308 | 169 / 357 | 366 / 191 | 366 / 357 | 355 / 357 | 366 / 370 |
| 49908 R | 441 / 394 | 330 / 312 | 363 / 321 | 189 / 394 | 441 / 189 | 441 / 394 | 394 / 394 | 441 / 369 |
| 49909 L | 391 / 339 | 309 / 338 | 381 / 310 | 195 / 339 | 391 / 157 | 391 / 339 | 370 / 339 | 391 / 341 |
| 49909 R | 388 / 402 | 334 / 352 | 411 / 316 | 185 / 402 | 388 / 202 | 388 / 402 | 377 / 402 | 388 / 360 |
| 49910 L | 381 / 348 | 299 / 313 | 359 / 309 | 174 / 348 | 381 / 162 | 381 / 348 | 349 / 348 | 381 / 358 |
| 49910 R | 360 / 393 | 309 / 332 | 404 / 328 | 179 / 393 | 360 / 193 | 360 / 393 | 360 / 393 | 360 / 367 |
| 49911 L | 403 / 357 | 283 / 311 | 392 / 289 | 182 / 357 | 403 / 165 | 403 / 357 | 366 / 357 | 403 / 348 |
| 49911 R | 424 / 347 | 313 / 335 | 397 / 330 | 199 / 347 | 424 / 182 | 424 / 347 | 435 / 347 | 424 / 360 |
| 49912 L | 380 / 356 | 290 / 330 | 358 / 313 | 163 / 356 | 380 / 149 | 380 / 356 | 370 / 356 | 380 / 348 |
| 49912 R | 391 / 357 | 330 / 348 | 371 / 305 | 185 / 357 | 391 / 181 | 391 / 357 | 367 / 357 | 391 / 368 |

## Reproduction

Run from the root with the [local data and environments](../README.md#run-locally). First reproduce [49j](49j-activity.md#reproduction), [49l](49l-fresh.md#reproduction-and-run-details) and the two brain conditions of [49w](49w-repeat.md#reproduce). The baseline reference check only needs the 49w recordings. See the [trial runner](../experiments/05_learning/49z_trials.py), [local rule](../experiments/05_learning/49z_policy.py), [input analysis](../experiments/05_learning/49z_inputs.py), [output gates](../experiments/05_learning/49z_report.py) and [cell audit](../experiments/05_learning/49z_cells.py).

```sh
export PYTHONPATH=src
.venv/bin/python -m pytest -q tests experiments/05_learning/*_checks.py
.venv/bin/python experiments/05_learning/49z_trials.py baseline
.venv/bin/python experiments/05_learning/49z_inputs.py
```

Continue after the input gate passes.

```sh
.venv/bin/python experiments/05_learning/49z_trials.py local_DM1,local_DM4,count_DM1,count_DM4,local_control
.venv/bin/python experiments/05_learning/49z_report.py
.venv/bin/python experiments/05_learning/49z_cells.py
.venv-body/bin/python experiments/05_learning/49z_body.py
```

Each trial starts from the same stored model state. Brain simulations run for 300 ms, update conditional weights using only the preceding 200 scored ms, then run another 700 ms. Count-based weights apply from trial onset. Each case repeats the simulation even when no weights change. No baseline continuation is substituted. For the physical replay use the local 42c gait as in [49s](49s-body.md).

The runner saves a file only after both source sides and both odours finish for a seed. Existing completed files are reused. Use separate output sets for different settings. The initial local run interrupted three baseline workers due to memory pressure and resumed missing seeds with smaller batches. Each baseline batch checked seed 49804 before contributing data. The held-out simulation used two disjoint seed batches. No trials were dropped.

After the brain gate passes, run the two protected conditions and [render the figure](../experiments/05_learning/49z_plot.py).

```sh
.venv/bin/python experiments/05_learning/49z_trials.py protect_DM1,protect_DM4
.venv/bin/python experiments/05_learning/49z_report.py --protect
.venv/bin/python experiments/05_learning/49z_plot.py --protect
```
