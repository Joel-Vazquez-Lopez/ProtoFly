# 49p · Broad antennal positive control

## Plan before running

Apply the 49o test to the full antennal Orco-like population used for steering in 44, keeping 49o's ×5 KC scale, 50 Hz BPN drive, four disabled DNge054 → DNg100 connections and controller settings. Use both source sides (100 versus 20 Hz) and 49501–6. Keep the two narrow input generators silent and add one bilateral broad generator. Pair seeds within this condition. Separate runs with different numbers of inputs do not share identical Poisson draws.

Use exactly the [49o thresholds](49o-lateral.md) on signs, paired differences, walking windows and gated turn. This checks whether the movement configuration can still steer when driven broadly. If broad passes and a narrow odour fails, the narrow encoding needs attention. This comparison changes both the number and identity of activated cells, so it cannot identify which matters. It cannot establish reward-guided navigation.

## Result · 26 December 2026

**Passed.** The broad input drove 762 left and 767 right sensory neurons. Positive paired steering contrasts were +126, +133, +124, +126, +129 and +133 spikes. The model can generate opposite steering signs under the movement settings. [49o](49o-lateral.md) showed that this does not generalise to the two narrow channels.

| Source | DNa02 L | DNa02 R | DNg100 L | DNg100 R | Mean L−R | Walking | Gated turn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Left | 97.50 | 26.33 | 56.00 | 51.33 | +71.17 | 100% | +0.781 |
| Right | 31.83 | 89.17 | 39.83 | 33.17 | −57.33 | 100% | −0.699 |

Run the [broad control](../experiments/05_learning/49p_broad.py) with `PYTHONPATH=src python experiments/05_learning/49p_broad.py` after 49l. This reuses the 49o runner, saving windows as `results/exp49o_broad.npz`. See [49r](49r-mixture.md) for a joint steering and identity test.
