# 49z body check · Does conditional plasticity preserve turning?

## Plan before viewing 49z motor outcomes

Replay the held-out baseline and both conditional reward assignments in the [49s](49s-body.md) NeuroMechFly configuration, irrespective of the brain gate. Use all 49907–12 trials, two odours, both sides and three conditions, for 72 replays. Use the same hand-set lesion, BPN drive, sensory mixture, KC scale, gait, gain, filter and walking gate. The brain commands are prerecorded. Body motion does not change sensory input.

**Preservation.** Apply the unchanged physical gate by side and odour to each condition. Require at least 5/6 correctly signed yaw changes, mean yaw toward the stimulated side ≥0.10 rad, mean sampled path ≥5 mm and upright z ≥0.8 at every 50 ms endpoint. Require all sides and odours to pass under both assignments to call steering reliable after the update. Report baseline separately and check paired changes.

**Directional transfer.** For each odour compare signed yaw toward the stimulus after matched reward versus after rewarding the other odour. Require ≥0.10 rad mean increase, positive difference on ≥10/12 trials and positive mean on both sides, separately for both assignments. These are engineering thresholds. Turning further under fixed input is not learned choice. No body parameters are fitted and this cannot unlock experiment 50.
