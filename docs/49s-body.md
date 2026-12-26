# 49s · Do the recorded spikes turn the simulated body?

## Plan before running

Replay all 18 consecutive 50 ms windows for each of the 12 trials in each condition. Include DM1, DM4 (49o), broad (49p) and both mixtures (49r) regardless of their neural results. Start a reset, warmed-up NeuroMechFly with the same locally trained 42c gait each time. Use the actual 46d gait update at the physics timestep. Hand-set walking drive is DNg100 total divided by 8 capped at 1. Start walking, stop after two windows below 0.25, restart at ≥0.5. Filter clipped 0.4 × DNa02 L−R with a 100 ms time constant and start at zero turn. This tests the body downstream of the diagnostic four-edge lesion and 50 Hz BPN drive.

For each condition and source side require the correct sign of net unwrapped thorax yaw in ≥5/6 trials (positive left, negative right), average signed turn toward that side ≥0.10 rad, mean horizontal path length ≥5 mm, and upright axis z component ≥0.8 at every sampled 50 ms endpoint. Both sides must pass. Report each yaw, minimum upright value and mean path by side. These thresholds are hand-set. The recorded brain input does not change as the body moves. There is no live sensing, reward, source choice or claim of approach. Run only on existing local assets.
