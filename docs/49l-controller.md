# 49l supplement · Would these spike counts command a turn?

## Plan before viewing the fresh motor results

Replay the fixed 46d controller arithmetic on all 49l windows, regardless of the primary outcome. This adds an engineering check and does not change the primary gate. The brain is still intact, without the 46d diagnostic removal of four DNge054 → DNg100 connections, background inputs or body feedback. Do not infer motion or food choice.

Start at the first scored window with walking enabled, zero low-drive history and zero filtered turn as in the 46d start state. This is a reset assumption since the first 100 ms are excluded. At 50 ms resolution apply hand-set drive min(1, DNg100 total / 8), stop after two successive windows below 0.25, restart at ≥0.5. Turn is clip(0.4 × DNa02 L−R, −1, 1). Approximate the 100 ms low-pass filter by its continuous exponential solution within each constant window. Average filtered turn over time with stopped windows contributing zero. Report the ungated mean too.

For a usable turn command require at least half the scored windows walking in both DM1 conditions, mean DM1 B−A gated turn ≤−0.05, negative in at least 10 of 12 pairs and absolute DM4 mean change <0.05. Hand-set diagnostic cutoffs. As a sensitivity check also initialise stopped. No parameter tuning.

## Result · 26 December 2026

**Failed under both initial states.** Of 216 windows per condition, the DM1 walking gate was open in 22 (10.2%) at baseline and 15 (6.9%) after deletion. Both fall far short of 50%. The mean gated change was −0.0056 versus the required −0.05. Only 5 of 12 seeds shifted negatively. Initialising stopped lowered walking time further.

| Start | Odour | Walking windows A → B | Ungated A → B | Gated A → B | Δ | Negative |
|---|---|---:|---:|---:|---:|---:|
| Walking | DM1 | 22 → 15 | -0.2180 → -0.1864 | +0.0152 → +0.0096 | -0.0056 | 5 |
| Walking | DM4 | 16 → 16 | -0.6158 → -0.5938 | +0.0080 → +0.0084 | +0.0004 | 0 |
| Stopped | DM1 | 4 → 0 | -0.2180 → -0.1864 | +0.0047 → +0.0000 | -0.0047 | 1 |
| Stopped | DM4 | 0 → 0 | -0.6158 → -0.5938 | +0.0000 → +0.0000 | +0.0000 | 0 |

The [controller replay](../experiments/05_learning/49l_controller.py) tests the arithmetic only. [46d](embodiment.md) used 50 Hz BPN drive, the diagnostic lesion, broad antennal input and a moving body. The weak walking signal here cannot be generalised to that setup.
