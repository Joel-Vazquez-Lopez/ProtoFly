# 49s · Do the recorded spikes turn the simulated body?

## Plan before running

Replay all 18 consecutive 50 ms windows for each of the 12 trials in each condition. Include DM1, DM4 (49o), broad (49p) and both mixtures (49r) regardless of their neural results. Start a reset, warmed-up NeuroMechFly with the same locally trained 42c gait each time. Use the actual 46d gait update at the physics timestep. Hand-set walking drive is DNg100 total divided by 8 capped at 1. Start walking, stop after two windows below 0.25, restart at ≥0.5. Filter clipped 0.4 × DNa02 L−R with a 100 ms time constant and start at zero turn. This tests the body downstream of the diagnostic four-edge lesion and 50 Hz BPN drive.

For each condition and source side require the correct sign of net unwrapped thorax yaw in ≥5/6 trials (positive left, negative right), average signed turn toward that side ≥0.10 rad, mean horizontal path length ≥5 mm, and upright axis z component ≥0.8 at every sampled 50 ms endpoint. Both sides must pass. Report each yaw, minimum upright value and mean path by side. These thresholds are hand-set. The recorded brain input does not change as the body moves. There is no live sensing, reward, source choice or claim of approach. Run only on existing local assets.

## Result · 26 December 2026

**Broad input and the DM1 blend passed on both sides.** Narrow DM1 and DM4 passed only for sources on the right. Adding a 20/4 Hz shared component raised the left-source success count from 2/6 to 6/6 for DM1, and from 0/6 to 2/6 for DM4 on different seeds. All 60 replays met the path and sampled upright criteria. Each replay uses a reset body and recorded spike counts. A successful turn in this test does not establish a learned preference or closed-loop approach.

![Trajectories from all five conditions](49s-trajectories.png)

49o denotes the two narrow inputs and broad control. 49r denotes the blends. Yaw is positive left and negative right, measured in radians. Trial order follows seeds 49501–6 for 49o and 49601–6 for 49r. Path is the horizontal distance accumulated over 50 ms samples.

| Condition and side | Six yaw changes | Mean yaw | Correct | Mean path (mm) | Min up | Gate |
|---|---|---:|---:|---:|---:|---|
| 49o_DM1 L | -1.37, +1.04, +1.00, -0.74, -1.04, -0.88 | -0.330 | 2/6 | 14.73 | 0.910 | fail |
| 49o_DM1 R | -1.35, -0.49, -0.27, -1.25, -0.99, -1.39 | -0.957 | 6/6 | 13.67 | 0.912 | pass |
| 49o_DM4 L | -1.63, -0.81, -0.79, -1.57, -0.88, -1.01 | -1.116 | 0/6 | 13.76 | 0.904 | fail |
| 49o_DM4 R | -1.67, -0.64, -0.76, -0.77, -1.56, -1.12 | -1.087 | 6/6 | 12.99 | 0.922 | pass |
| 49o_broad L | +1.67, +2.08, +1.46, +2.08, +1.99, +1.33 | +1.768 | 6/6 | 12.38 | 0.932 | pass |
| 49o_broad R | -1.61, -1.66, -1.78, -1.67, -1.76, -1.66 | -1.691 | 6/6 | 11.94 | 0.908 | pass |
| 49r_DM1 L | +1.17, +1.60, +1.52, +1.35, +1.59, +1.96 | +1.532 | 6/6 | 13.90 | 0.929 | pass |
| 49r_DM1 R | +0.50, -1.53, -1.22, -1.70, -1.52, -1.34 | -1.135 | 5/6 | 13.10 | 0.920 | pass |
| 49r_DM4 L | -0.67, +0.51, -0.80, -0.71, +0.44, -1.38 | -0.434 | 2/6 | 14.20 | 0.919 | fail |
| 49r_DM4 R | -1.67, -1.01, -1.76, -1.60, -1.03, -1.68 | -1.457 | 6/6 | 12.93 | 0.926 | pass |

The [body script](../experiments/05_learning/49s_body.py) requires the saved 49o, 49p and 49r windows, FlyGym 2.1.1 and the local [42c](../experiments/04_embodiment/42c_train_gait_strong_turning.py) gait at `results/exp42c_best.npy`. This gait file is not tracked. The [plot script](../experiments/05_learning/49s_plot.py) uses Matplotlib. Use a fresh results directory for changed gait parameters, since the body script reuses completed runs.

```sh
PYTHONPATH=src .venv-body/bin/python experiments/05_learning/49s_body.py 49o_DM1 49o_DM4 49o_broad 49r_DM1 49r_DM4
.venv/bin/python experiments/05_learning/49s_plot.py
```

See [49t](49t-stronger.md) for the 50/10 Hz follow-up.
