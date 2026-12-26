# 49l · Does the steering difference repeat?

## Plan and pass criteria, written before running

Use 12 new paired test seeds 49101–49112, fixed in advance. For each, reset the intact 49j brain and compare A (KC → target MBON ×5) with B (same scale, same 113 hand-selected KC outputs set to zero) for DM1 and DM4, using identical sensory draws within pairs. Freeze 49j's mask, verify the saved node order and replay seed 49004 DM1 A and B against all saved neuron counts before starting. Exclude that check from analysis. No refitting, reward, body lesion or control C rerun. DM4 controls for odour specificity. The previous inactive-cell control was weak.

Count [100,1000) ms. Primary effect per seed is B minus A in DNa02 left minus right, with negative direction predicted from 49j. Require all of the following for replication, using hand-set diagnostic thresholds.

- DM1 mean ≤ −5 spikes (half the exploratory magnitude), negative on at least 10/12 seeds.
- Absolute DM4 mean <5 and DM1 change more negative than DM4 on at least 10/12 matched seeds. Ties count against the prediction.
- Upstream gate from 49h on pooled counts, DM1 target MBON loss ≥30% and absolute DM4 change <10%. Report this separately even if steering fails.

Report paired values, mean and 95% Student t intervals across seed differences, exact one-sided sign tails against probability 0.5 (ties treated as failures), side-specific means, walking totals and individual sides. Save 18 consecutive 50 ms windows and whole-brain counts locally. Treat failure as lack of replication at these criteria, not proof of no effect. If steering passes, check whether the signal survives the movement controller. If steering fails, test whether the same inputs can support reward-specific memory in held-out trials before more body work. This diagnostic cannot unlock experiment 50.

### Seed correction before any new paired result

The initial process was launched with 49101–49112. On reviewing 49 and 49d, I found 49101–2 were used for training there. Exclude both unconditionally and shift the entire fixed range to **49103–49114**. The first process may finish its original range, with only 49103–12 retained, then the corrected script resumes for 49113–14. No outcomes informed this correction. All other criteria stand.

## Result · 26 December 2026

**Steering failed. The upstream effect replicated.** The target response fell 32.09% to DM1 and rose 0.42% to DM4. DM1 steering shifted +3.25 spikes on average, opposite the −10 exploratory mean in 49j. Only 5/12 pairs moved in the predicted direction and 5/12 were more negative than DM4. The predicted threshold was 10/12 on each. There is no reliable directional effect here.

The two-sided 95% t intervals below describe variation over seeds for one fixed brain and mask. The one-sided sign tails for negative changes were 0.8062 for DM1, 0.6128 for DM4 and 0.8062 for DM1 minus DM4. The latter contrast averaged +2.00 [−6.65, +10.65] spikes.

| Odour | Population | A | B | Change | Paired Δ [95% interval] |
|---|---|---:|---:|---:|---:|
| DM1 | MBON | 325.17 | 220.83 | -32.09% | -104.33 [-122.85, -85.82] |
| DM1 | DNa02 L | 54.67 | 56.50 | +3.35% | +1.83 [-3.49, +7.15] |
| DM1 | DNa02 R | 73.00 | 71.58 | -1.94% | -1.42 [-8.32, +5.49] |
| DM1 | DNg100 L | 1.58 | 0.42 | -73.68% | -1.17 [-2.24, -0.09] |
| DM1 | DNg100 R | 1.33 | 0.33 | -75.00% | -1.00 [-1.86, -0.14] |
| DM1 | DNg100 total | 2.92 | 0.75 | -74.29% | -2.17 [-4.08, -0.25] |
| DM1 | DNa02 L−R | -18.33 | -15.08 | — | +3.25 [-7.28, +13.78] |
| DM4 | MBON | 300.25 | 301.50 | +0.42% | +1.25 [-11.82, +14.32] |
| DM4 | DNa02 L | 36.83 | 37.17 | +0.90% | +0.33 [-2.34, +3.01] |
| DM4 | DNa02 R | 90.67 | 89.75 | -1.01% | -0.92 [-5.14, +3.31] |
| DM4 | DNg100 L | 0.42 | 0.75 | +80.00% | +0.33 [+0.02, +0.65] |
| DM4 | DNg100 R | 0.42 | 0.67 | +60.00% | +0.25 [-0.04, +0.54] |
| DM4 | DNg100 total | 0.83 | 1.42 | +70.00% | +0.58 [+0.01, +1.16] |
| DM4 | DNa02 L−R | -53.83 | -52.58 | — | +1.25 [-5.13, +7.63] |

Walking totals fell from 35 to 9 spikes for DM1, but rose from 10 to 17 for DM4 across the same 12 pairs. Low baseline counts make relative changes large. These secondary results do not meet an odour-specific motor criterion. The [window analysis](49l-controller.md) measures how little time the walking gate actually stayed open.

### Paired results

All steering changes are B minus A in left minus right spikes. Difference subtracts the DM4 change from the DM1 change.

| Seed | DM1 MBON A→B | DM4 MBON A→B | DM1 Δ(L−R) | DM4 Δ(L−R) | Difference |
|---|---:|---:|---:|---:|---:|
| 49103 | 321→225 | 310→314 | +6 | -2 | +8 |
| 49104 | 357→211 | 303→307 | +14 | +12 | +2 |
| 49105 | 310→215 | 302→284 | +30 | +6 | +24 |
| 49106 | 347→217 | 316→313 | +21 | +15 | +6 |
| 49107 | 317→207 | 311→308 | -19 | -10 | -9 |
| 49108 | 322→218 | 295→285 | +6 | -5 | +11 |
| 49109 | 336→240 | 298→281 | -19 | -8 | -11 |
| 49110 | 291→211 | 319→315 | +5 | +8 | -3 |
| 49111 | 306→254 | 273→330 | -10 | +14 | -24 |
| 49112 | 286→215 | 271→283 | -9 | -16 | +7 |
| 49113 | 353→228 | 294→275 | -9 | -2 | -7 |
| 49114 | 356→209 | 311→323 | +23 | +3 | +20 |

### Reproduction and run details

Both reference conditions reproduced the entire 49004 DM1 count vector before testing. The initial job produced excluded files for 49101–2. The corrected range ran in local batches sharing the same settings. Two jobs overlapped on 49108 and printed identical MBON and motor counts. Each eligible seed enters the analysis exactly once. Every motor count matched the sum of its 18 windows. The saved files are ignored by Git.

Run from the root after the [49j replay](49j-activity.md#reproduction), in the brain environment. The [runner](../experiments/05_learning/49l_replay.py) skips completed seeds. Use a clean results directory for changed configurations.

```sh
PYTHONPATH=src python experiments/05_learning/49l_replay.py
python experiments/05_learning/49l_analyse.py
python experiments/05_learning/49l_controller.py
python experiments/05_learning/49m_memory.py
```

The next test is [49m](49m-memory.md), a local reward-history rule.
