# A02 · Does activity persist when walking drive ends?

## Plan before simulation

Keep the A01 intact brain, trained body and empty world. Repeat seed 620101 and use a second seed 620102. Provide the same BPN input for 5 simulated seconds and change only its rate to zero for the next 55. Never reset at withdrawal. Run two low-priority workers. Verify the first 100 windows at seed 620101 match A01 on input counts, spikes, commands and pose within 1e-7. Require the A01 integrity checks and no input pulses after withdrawal. Report the first and last post-drive active windows, total and motor spikes, walking duration, displacement, and activity in the final ten seconds for each seed.

Classify persistence only if there are spikes in each of the last ten one-second bins on both seeds. Sustained walking requires a qualifying bout during the final ten seconds on both seeds using A01 criteria. Report any transient and any residual physical movement after the walking command stops. Separate brain activity, motor commands and physics. If activity dies out, inspect the resting equations before proposing a mechanism for intrinsic activity.

For A01 and both repeats also quantify net heading rotations from unwrapped yaw, per-side DNa02 counts and the sign of their difference in the common first five seconds. Flag a repeated steering bias if all distinct seeds turn at least one full rotation in the same direction with corresponding DNa02 imbalance. This is a diagnostic on two seeds, with no bias correction or model tuning.
