# A73 · Where does reversal accuracy go?

## Plan before analysis

Use the full A72 command histories and A68 turn and A72 guard replays. For each of 135 reversals, record signed sums of DNa02-derived clipped target (all samples), filtered turn (all samples), filtered turn when walking, and physical yaw. For any yaw miss assign the first nonpositive sum in this order, with a special category for no walking. Report left/right, time since cue, active fraction, reset count and counts of correct physical turns with weak yaw (<0.05 rad). Compare with the sign of measured receptor contrast for diagnostic purposes only. This is descriptive attribution, not proof of neural causation. Treat ≥half of misses in one category as a predominant limitation.

For a separate causal command-only test, retain the last three completed windows of raw turn targets and compute their mean, clearing at an A54 sensory reset. Feed the mean through A54 unchanged. Compare weighted signed sums of filtered steering while walking on A71 with unmodified A54. Require ≥5 additional positive reversals out of 135, no directional count decrease, and no loss of initial directions to justify a body replay. No ground-truth signs, timing, training or schedule inputs. Keep negative outcomes.

## Results

Of the 22 A72 guard misses, 11 had a positive filtered sum during walking but negative physical yaw. All 11 were left. Five failed at the clipped motor signal, two after filtering, three at overlap with walking and one during complete inactivity. Physical transfer thus met the half-of-misses criterion exactly. The corresponding count for A68 turn was 15/26. Measured receptor contrast summed toward the requested direction in all 135 epochs. It was never used as a substitute steering target. Of the 113 correct guard reversals, five left and six right accumulated under 0.05 rad.

The causal moving average reduced correct command signs from 64 to 63 left and from 48 to 41 right. Initial directions also fell from 14 to 13. It failed the screen, so no body replay was run for that rule. A signed sum is a diagnostic proxy. Body inertia and the within-window ramp can change the physical response.

[Per-epoch decomposition](phase2-a73-epochs.csv) · [Analysis](../experiments/06_autonomy/reversal_source.py)
