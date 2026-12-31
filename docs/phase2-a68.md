# A68 · Grip release versus steering at restart

## Plan before simulation

A67 found two supporting legs at the index release. Total estimated vertical load changed from 0.45 to 1.45 body weights in one sample around release. The applied steering also changed from −0.203 at the prior stop to −0.834 by the end of the restart window. Test each transition separately on all 16 A57 recordings with the A66 original controller. Compare against the archived original. Require a fresh unmodified replay of 657014 to agree in poses and millisecond up within 1e−7.

* Grip fades outgoing adhesion from one to zero by smoothstep between 5 and 15 ms into each restart. No other change.
* Turn extends only the applied steering interpolation from 10 to 50 ms on restart. The underlying filter, steering endpoints, stride, lift and adhesion stay unchanged.

A restart follows prior walking and at least one stopped window. First start is unchanged. Record the six foot commands, residual loads, up, steering ramp and restart events. Check actual adhesion inputs against planned values, preserve the A66 original horizontal correction and freeze stops. No cues, seed or schedule access in either rule.

## Criteria

Use 1 ms up ≥0.8 throughout both 657014 and 657001 for rescue. Require 16/16 upright, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% each direction, ≥36/48 late turns and ≥90% A56 median speed. Require ≥112 correct for steering preservation. Report A57 separately. Compare the first 100 ms minimum up after the index restart and first loss against original. Only call a solution if rescue, steering and all ten gates pass. Keep every failure. Two low-priority workers maximum, no defaults changed. Further experiments require their own plans.

## Results

The unmodified 657014 replay matched A66. Extending the steering interpolation kept all 16 upright at 1 ms. The index minimum over the first 100 ms improved from −0.810 to 0.922. The largest applied steering increment there fell from 0.00973 to 0.00190 per physics tick. Grip fading reached −0.856 and overturned 657014 at 1613 ms and 657011 at 4007 ms (first up below 0.8).

| Metric | A66 original | Grip fade | Steering ramp |
|---|---:|---:|---:|
| Upright | 15 | 14 | 16 |
| Upright pauses | 12 | 11 | 12 |
| Correct reversals | 112 | 109 | 109 |
| Left of 67 | 57 | 57 | 51 |
| Right of 68 | 55 | 52 | 58 |
| Initial directions | 15 | 15 | 14 |
| Full histories | 4 | 3 | 1 |

Neither preserved steering or passed all criteria. Grip fading changed the commanded adhesion and therefore also affects signed load estimates. The steering ramp kept grip timing unchanged. It protected the recorded body on this panel but the effects of earlier restarts accumulate. No direct neural intervention was tested.

[History scores](phase2-a68-histories.csv) · [All gates](phase2-a68-gates.csv) · [Turns](phase2-a68-epochs.csv) · [Restarts](phase2-a68-restarts.csv) · [Grip data](phase2-a68-grip.npz) · [Steering data](phase2-a68-turn.npz)
