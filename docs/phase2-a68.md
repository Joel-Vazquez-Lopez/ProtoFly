# A68 · Grip release versus steering at restart

## Plan before simulation

A67 found two supporting legs at the index release. Total estimated vertical load changed from 0.45 to 1.45 body weights in one sample around release. The applied steering also changed from −0.203 at the prior stop to −0.834 by the end of the restart window. Test each transition separately on all 16 A57 recordings with the A66 original controller. Compare against the archived original. Require a fresh unmodified replay of 657014 to agree in poses and millisecond up within 1e−7.

* Grip fades outgoing adhesion from one to zero by smoothstep between 5 and 15 ms into each restart. No other change.
* Turn extends only the applied steering interpolation from 10 to 50 ms on restart. The underlying filter, steering endpoints, stride, lift and adhesion stay unchanged.

A restart follows prior walking and at least one stopped window. First start is unchanged. Record the six foot commands, residual loads, up, steering ramp and restart events. Check actual adhesion inputs against planned values, preserve the A66 original horizontal correction and freeze stops. No cues, seed or schedule access in either rule.

## Criteria

Use 1 ms up ≥0.8 throughout both 657014 and 657001 for rescue. Require 16/16 upright, ≥15/16 each upright pauses, physical recoveries, strong advances and correct initial turns, ≥110/135 reversals, ≥80% each direction, ≥36/48 late turns and ≥90% A56 median speed. Require ≥112 correct for steering preservation. Report A57 separately. Compare the first 100 ms minimum up after the index restart and first loss against original. Only call a solution if rescue, steering and all ten gates pass. Keep every failure. Two low-priority workers maximum, no defaults changed. Further experiments require their own plans.
