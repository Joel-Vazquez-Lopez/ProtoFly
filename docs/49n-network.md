# 49n · Express reward-dependent weights in the whole brain

## Plan before running

Apply the 49m rule without tuning. Use the same 12 recorded training presentations from intact condition A (49103–8, both odours). Give the local update binary KC activity and a direct reward or omission signal, then express the resulting depression once at existing KC → target MBON connections. Compare DM1 rewarded, DM4 rewarded and alternating reward. No deleted synapses, no externally computed odour-specific mask, no simulated dopamine or online feedback during training. Hand-set choices are those in [49m](49m-memory.md), including scale ×5, gain 3 and delayed expression.

Verify baseline seed 49103 DM1 exactly against saved whole-brain counts in each run. Measure the six held-out paired seeds 49109–14 in both odours with frozen weights. Use the identical baseline trials of 49l. These seeds were held out of learning but also used for the 49m proxy, so this is a mechanistic follow-up on the same split. An independent replication would still be needed.

For each reward assignment require pooled target MBON spikes to fall ≥30% to the rewarded odour, change by <10% in absolute magnitude to the other odour and decrease on at least 5/6 rewarded pairs. Require absolute changes below 10% for both odours in the alternating control. Both assignments and control must pass for bidirectional specificity. Report steering and walking by side descriptively. A pass here cannot validate navigation. On failure compare KC input removal with the earlier deletion and localise the shortfall before choosing another rule.

## Result · 26 December 2026

**Both reward assignments failed the 30% gate.** DM1 reward reduced DM1 spikes by 29.62% and increased DM4 by 0.68%. DM4 reward reduced DM4 by 27.12% and DM1 by 3.32%. The rewarded response decreased in 6/6 test pairs in both directions. The alternating control passed, with drops of 3.58% and 5.83%. The change followed the assigned reward, but the prespecified effect size was missed. Training used recorded activity and directly supplied reward. The fly has not demonstrated learned approach.

Baseline checks passed in all three runs. No targeted weight was zeroed by the rule. The smallest factor was 0.0498 for each rewarded assignment and 0.2636 for the control. Means below are baseline → frozen weights in spikes per 900 ms. The second table gives target MBON totals per trial as DM1 / DM4.

| Condition | Odour | MBON | DNa02 L | DNa02 R | DNg100 L | DNg100 R |
|---|---|---:|---:|---:|---:|---:|
| DM1 | DM1 | 321.33 → 226.17 | 55.67 → 60.00 | 67.83 → 65.83 | 1.83 → 1.17 | 1.50 → 1.00 |
| DM1 | DM4 | 294.33 → 296.33 | 37.17 → 36.33 | 87.33 → 93.83 | 0.67 → 0.67 | 0.67 → 0.50 |
| DM4 | DM1 | 321.33 → 310.67 | 55.67 → 53.50 | 67.83 → 70.17 | 1.83 → 1.17 | 1.50 → 1.00 |
| DM4 | DM4 | 294.33 → 214.50 | 37.17 → 39.83 | 87.33 → 86.00 | 0.67 → 0.50 | 0.67 → 0.50 |
| control | DM1 | 321.33 → 309.83 | 55.67 → 52.67 | 67.83 → 76.67 | 1.83 → 0.83 | 1.50 → 0.67 |
| control | DM4 | 294.33 → 277.17 | 37.17 → 39.67 | 87.33 → 84.33 | 0.67 → 0.50 | 0.67 → 0.17 |

| Seed | A | DM1 rewarded | DM4 rewarded | Alternating |
|---|---:|---:|---:|---:|
| 49109 | 336 / 298 | 232 / 281 | 323 / 205 | 302 / 297 |
| 49110 | 291 / 319 | 222 / 324 | 280 / 217 | 275 / 280 |
| 49111 | 306 / 273 | 224 / 297 | 309 / 206 | 304 / 275 |
| 49112 | 286 / 271 | 251 / 265 | 307 / 214 | 358 / 255 |
| 49113 | 353 / 294 | 225 / 296 | 341 / 231 | 310 / 274 |
| 49114 | 356 / 311 | 203 / 315 | 304 / 214 | 310 / 282 |

Use the saved [49l](49l-fresh.md) results. Run the [network](../experiments/05_learning/49n_network.py) for each assignment and then the [analysis](../experiments/05_learning/49n_analyse.py). See [49q](49q-attribution.md) for the matched comparison by MBON type.

```sh
for assignment in DM1 DM4 control; do
  PYTHONPATH=src python experiments/05_learning/49n_network.py "$assignment"
done
python experiments/05_learning/49n_analyse.py
```
