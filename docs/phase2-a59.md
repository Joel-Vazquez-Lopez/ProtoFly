# A59 · Coordinate starts, stops and turns at stance transitions

## Plan before analysis or simulation

Replay all 16 A57 histories with A56 walking and A54 steering unchanged. Compare two hand-designed mechanical transitions against the archived A56 body. At 10 Hz with 60% stance, each 50 ms half-cycle begins with 10 ms of overlapping commanded stance. This is gait phase, not measured foot contact. The rules below use only present and past motor commands, internal gait phase and the existing actuator state. No cue labels, intervention times, future samples, forced walking or posture resets. Keep the 100 ms filter, sensory resets, trained gait, warmup and body unchanged.

* **Blend.** At each walking half-cycle interpolate from the previous applied turn to the current filtered turn over the 10 ms overlap using a cubic smoothstep. On the first step from rest blend from neutral joint targets over that interval. Stop on the existing half-cycle boundary, hold the last joint targets with all six adhesion commands on, and resume blending from the held steering state.
* **Ramp.** Use the same turn and initial joint blending. Ramp gait speed linearly from zero to one over 10 ms at each start and back to zero over 10 ms at each stop. Integrate with midpoint speeds so the start loses and stop adds exactly 5 ms of gait phase, leaving the body at the center of overlapping stance. Continue turn blending at walking window boundaries. Hold the applied turn during braking, command all six adhesions during stops and hold pose once stationary. No new swing initiated during braking.

Record 50 ms poses and filtered steering, plus 1 ms upright and largest actuator change per window. Require matching filter, finite traces, expected gait phase and independently checked transitions. Report the 657014 fall separately. No more than two low-priority workers. No retuning or controller changes outside the experiment.

## Pass criteria

Use the A57 physical definitions, including no lag correction. For a useful mechanical candidate require all 16 histories upright (minimum up ≥0.8 at 1 ms samples), ≥15/16 each physical pauses, final recovery and strong advance, ≥15/16 initial turns, ≥110/135 reversals, ≥80% in each direction, ≥36/48 correct last-three reversals, and median strong speed ≥90% of A56. Require every criterion. If both pass prefer more complete physical passes, then more correct reversals, then Blend. Also report the full A57 validation criteria separately, including ≥12/16 complete passes and the unchanged neural restart gate. This is a development panel, not independent validation. No promotion or follow-up experiment.
