# A01 · One minute in an empty arena

## Plan before simulation

Start a separate Phase 2 series for continuous behaviour. Preserve all earlier learning protocols. Run one fly twice from the same rested neural state and warmed body on flat ground for 60 uninterrupted simulated seconds per condition, seed 620101. No food, odour, taste, goal, sampling, choice rule, reward signal, learned trace, lesion or weight scaling. Use the default whole-brain LIF model with its native model refractory settings in both conditions. Use zero external drive in the primary run. In the positive control only, stimulate the existing bilateral BPN targets with the legacy 50 Hz Poisson input and 250 × 0.275 mV pulses. Record input events separately. No reset inside a run. Use at most two low-priority workers.

Every 50 ms log all-neuron spike totals, bilateral DNg100, DNa02 and MN9 counts, BPN spikes, motor commands and thorax position, heading and upright orientation. Start stationary. Use the existing forward gate (start at four spikes, stop after two successive windows below two), DNa02 left minus right times 0.4 clipped to ±1, 100 ms steering smoothing and the 42c gait. Keep the standing pose neutral before the first walking command. The gait and motor decoding are engineered. No sensory feedback from body to brain in this empty environment.

Require 1,200 consecutive windows per condition, 60 seconds of physics and brain time after warmup, finite states, minimum upright ≥0.8, no input pulses when off and nonzero pulses when on. Reconstruct commands from spike counts. Report total spikes, number of active neurons, first and last activity, walking fraction, bouts, path length, displacement and first versus last 10 seconds. Count movement as neural locomotion only with a walking command lasting ≥0.5 seconds and displacement ≥1 mm during that bout. Distinguish settling or passive drift from walking. Test sustained driven locomotion by requiring a qualifying bout during the final 10 seconds. Rest is a valid observation.

If the undriven system stays silent, test persistence after withdrawing a brief drive without resetting the brain or body. Do not prescribe random exploration, sleep, feeding or grooming to make the output look natural. These are engineering diagnostics, with one seed per condition and no claim of biological validation.

## Results

Both conditions passed the clock, posture, input and command checks. At rest there were zero spikes, zero walking commands and 0.0042 mm of passive settling. This is a fixed point of the [equations](../src/protofly/neural/lif.py). Voltage starts at rest (−52 mV), synaptic drive starts at zero and there is no intrinsic fluctuation to take voltage above −45 mV.

With 95,843 input pulses, 4,765 of 139,255 neurons fired 6,021,627 spikes. One continuous walking bout passed the final-window check. The body travelled 676.27 mm yet finished only 5.73 mm from the start. Left and right DNa02 emitted 6,643 and 1,529 spikes. Net heading changed by 20.03 left rotations. The positive control shows mobility with a pronounced bias.

[First and last ten seconds](phase2-a01-summary.csv) · [Withdrawal test](phase2-a02.md)
