# 49z body check · Does conditional plasticity preserve turning?

## Plan before viewing 49z motor outcomes

Replay the held-out baseline and both conditional reward assignments in the [49s](49s-body.md) NeuroMechFly configuration, irrespective of the brain gate. Use all 49907–12 trials, two odours, both sides and three conditions, for 72 replays. Use the same hand-set lesion, BPN drive, sensory mixture, KC scale, gait, gain, filter and walking gate. The brain commands are prerecorded. Body motion does not change sensory input.

**Preservation.** Apply the unchanged physical gate by side and odour to each condition. Require at least 5/6 correctly signed yaw changes, mean yaw toward the stimulated side ≥0.10 rad, mean sampled path ≥5 mm and upright z ≥0.8 at every 50 ms endpoint. Require all sides and odours to pass under both assignments to call steering reliable after the update. Report baseline separately and check paired changes.

**Directional transfer.** For each odour compare signed yaw toward the stimulus after matched reward versus after rewarding the other odour. Require ≥0.10 rad mean increase, positive difference on ≥10/12 trials and positive mean on both sides, separately for both assignments. These are engineering thresholds. Turning further under fixed input is not learned choice. No body parameters are fitted and this cannot unlock experiment 50.

## Result · 26 December 2026

**Preservation failed on one source side. Directional transfer failed for both odours.** At baseline the body turned correctly 22 times out of 24. DM1 reward reproduced 22/24 and DM4 reward reached 24/24. The 4/6 left DM4 result was already present at baseline. DM1 reward left it unchanged, below the required 5/6. All path and upright criteria passed.

| Test odour | Matched minus opposite reward, mean rad | Left / right means | Positive pairs |
|---|---:|---:|---:|
| DM1 | −0.101 | −0.038 / −0.165 | 2/12 |
| DM4 | +0.245 | +0.670 / −0.180 | 4/12 |

DM4's positive average came from left sources. For right sources the average went the other way. The model's strong [MBON effect](49z-context.md) therefore did not yield a consistent turning advantage. Trials used a single fixed stimulus, and turning farther need not improve navigation. There was no simultaneous choice or feedback from motion.

Angles below are signed toward the stimulus, including right-source trials. Positive means correct. Each row gives the six held-out seeds in order.

| Reward condition | Test and side | Six turns (rad) | Mean | Correct | Path (mm) | Min up | Gate |
|---|---|---|---:|---:|---:|---:|---|
| baseline | DM1 L | +1.44, +1.69, +1.88, +1.88, +1.54, +1.48 | +1.652 | 6/6 | 11.32 | 0.944 | pass |
| baseline | DM1 R | +1.60, +1.70, +1.79, +1.63, +1.70, +1.75 | +1.695 | 6/6 | 12.05 | 0.923 | pass |
| baseline | DM4 L | +0.98, -0.78, +1.54, -0.42, +1.80, +2.23 | +0.891 | 4/6 | 13.97 | 0.921 | fail |
| baseline | DM4 R | +1.58, +1.34, +1.67, +0.74, +1.70, +1.57 | +1.430 | 6/6 | 12.24 | 0.913 | pass |
| local_DM1 | DM1 L | +1.39, +1.47, +1.80, +1.64, +1.54, +1.84 | +1.614 | 6/6 | 12.07 | 0.944 | pass |
| local_DM1 | DM1 R | +1.38, +1.24, +1.52, +1.67, +1.65, +1.72 | +1.530 | 6/6 | 12.32 | 0.914 | pass |
| local_DM1 | DM4 L | +0.98, -0.78, +1.54, -0.42, +1.80, +2.23 | +0.891 | 4/6 | 13.97 | 0.921 | fail |
| local_DM1 | DM4 R | +1.58, +1.34, +1.67, +0.74, +1.70, +1.57 | +1.430 | 6/6 | 12.24 | 0.913 | pass |
| local_DM4 | DM1 L | +1.44, +1.69, +1.88, +1.88, +1.54, +1.48 | +1.652 | 6/6 | 11.32 | 0.944 | pass |
| local_DM4 | DM1 R | +1.60, +1.70, +1.79, +1.63, +1.70, +1.75 | +1.695 | 6/6 | 12.05 | 0.923 | pass |
| local_DM4 | DM4 L | +1.49, +1.12, +1.99, +0.98, +1.63, +2.15 | +1.561 | 6/6 | 13.71 | 0.932 | pass |
| local_DM4 | DM4 R | +1.51, +0.90, +1.66, +0.39, +1.69, +1.35 | +1.250 | 6/6 | 12.32 | 0.915 | pass |

The [replay script](../experiments/05_learning/49z_body.py) uses the [49s gait and environment](49s-body.md). Run it after [49z](49z-context.md#reproduction).
