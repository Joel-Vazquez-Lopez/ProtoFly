# A03 · Is the repeated left turn imposed by the body?

## Plan before analysis

Replay the two A02 withdrawal histories through the same warmed 42c body with three versions of the recorded steering commands. Preserve the walking gate, initial posture, 100 ms filter, timestep, actuation and full uninterrupted minute. Use the recorded left-minus-right DNa02 target, its negative, and zero. These controls use the same walking windows since the empty arena has no body-to-brain input. They are diagnostics only. Run at most two low-priority workers, one per recorded history.

First require the unmodified playback to reproduce all original positions, yaw and upright values within 1e-7. Require continuous finite 60 s traces and minimum upright ≥0.8. Report net rotations, path length and displacement per condition. Attribute the dominant direction to steering commands only if both mirrored traces turn the other way with ≥50% of the original rotation magnitude and both zero-turn traces rotate ≤25% as much as their originals. Check signed DNa02 imbalance after withdrawal. If command bias dominates, inspect the upstream sources before changing the decoder. If the body dominates, test symmetric gait mechanics separately. No forced straightening or random steering.

## Results

All six replays passed. The two unmodified traces reproduced every sampled pose to the stated tolerance. Minimum upright across replays was 0.910. Post-drive DNa02 spikes were 6,075 left versus 1,507 right and 6,069 versus 1,595.

| Steering | Seed 620101 turns | Seed 620102 turns |
|---|---:|---:|
| Recorded | +18.35 | +18.14 |
| Mirrored | −18.74 | −18.57 |
| Zero | −1.95 | −1.59 |

Positive is left. The dominant left bias followed the steering command. With zero steering, the body still drifted right and travelled much farther. The gait can affect speed and curvature. This replay cannot establish how a brain receiving feedback from its body would respond.

[All paths and distances](phase2-a03-summary.csv) · [Input trace](phase2-a04.md)
