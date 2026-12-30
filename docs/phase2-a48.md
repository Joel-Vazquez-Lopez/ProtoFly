# A48 · Where does walking disappear during strong odour?

## Plan before analysis or simulation

Use the A39/A42 adapted reference, eight histories in both cue sequences. Recreate all 16 seven-second runs to capture A33 inputs. Require unchanged weights, streams and exact agreement with archived selected spikes and pooled counts. Replay both DNbe003 cells and the recurrent DNg100 pair, requiring every intact spike tick to match. Compare air (0.5–1.5 s) with strong odour (1.5–2.5 s). Record bilateral output, signed arrival mass by source, walking and strong steering. Count windows with correct signed steering and walking simultaneously. Use the original gate throughout.

Call forward output suppressed upstream of the gate if ≥12/16 runs have fewer than half as many DNg100 spikes as in air and ≤5/20 walking windows. Flag increased inhibition at DNbe003 or DNg100 if inhibitory magnitude rises and net contact mass falls in ≥12/16 runs. Flag severe loss of excitation separately if positive arrival mass falls below half in ≥12/16. Report the largest mean source shifts.

In fixed-input replay omit only strong-epoch arrivals on three paths, DNge054 to DNg100 (direct), DNge054 plus CB0543 to DNbe003 (indirect), then both. Propagate replayed DNbe003 spikes and retain bilateral DNg100 recurrence. Keep all other inputs fixed. Require unchanged pre-cue ticks. Call a path sufficient to restore forward activity in replay only with ≥16/20 strong walking windows and ≥70% of pre-cue forward spikes in ≥12/16 runs including ≥6/8 per sequence. Report gains even on failure. This is a localization test only. No changes to the behaving model, no inference of physical approach, no further experiment.
