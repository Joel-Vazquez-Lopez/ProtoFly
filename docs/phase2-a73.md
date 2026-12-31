# A73 · Where does reversal accuracy go?

## Plan before analysis

Use the full A72 command histories and A68 turn and A72 guard replays. For each of 135 reversals, record signed sums of DNa02-derived clipped target (all samples), filtered turn (all samples), filtered turn when walking, and physical yaw. For any yaw miss assign the first nonpositive sum in this order, with a special category for no walking. Report left/right, time since cue, active fraction, reset count and counts of correct physical turns with weak yaw (<0.05 rad). Compare with the sign of measured receptor contrast for diagnostic purposes only. This is descriptive attribution, not proof of neural causation. Treat ≥half of misses in one category as a predominant limitation.

For a separate causal command-only test, retain the last three completed windows of raw turn targets and compute their mean, clearing at an A54 sensory reset. Feed the mean through A54 unchanged. Compare weighted signed sums of filtered steering while walking on A71 with unmodified A54. Require ≥5 additional positive reversals out of 135, no directional count decrease, and no loss of initial directions to justify a body replay. No ground-truth signs, timing, training or schedule inputs. Keep negative outcomes.
