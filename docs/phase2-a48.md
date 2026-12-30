# A48 · Where does walking disappear during strong odour?

## Plan before analysis or simulation

Use the A39/A42 adapted reference, eight histories in both cue sequences. Recreate all 16 seven-second runs to capture A33 inputs. Require unchanged weights, streams and exact agreement with archived selected spikes and pooled counts. Replay both DNbe003 cells and the recurrent DNg100 pair, requiring every intact spike tick to match. Compare air (0.5–1.5 s) with strong odour (1.5–2.5 s). Record bilateral output, signed arrival mass by source, walking and strong steering. Count windows with correct signed steering and walking simultaneously. Use the original gate throughout.

Call forward output suppressed upstream of the gate if ≥12/16 runs have fewer than half as many DNg100 spikes as in air and ≤5/20 walking windows. Flag increased inhibition at DNbe003 or DNg100 if inhibitory magnitude rises and net contact mass falls in ≥12/16 runs. Flag severe loss of excitation separately if positive arrival mass falls below half in ≥12/16. Report the largest mean source shifts.

In fixed-input replay omit only strong-epoch arrivals on three paths, DNge054 to DNg100 (direct), DNge054 plus CB0543 to DNbe003 (indirect), then both. Propagate replayed DNbe003 spikes and retain bilateral DNg100 recurrence. Keep all other inputs fixed. Require unchanged pre-cue ticks. Call a path sufficient to restore forward activity in replay only with ≥16/20 strong walking windows and ≥70% of pre-cue forward spikes in ≥12/16 runs including ≥6/8 per sequence. Report gains even on failure. This is a localization test only. No changes to the behaving model, no inference of physical approach, no further experiment.

## Results

**The largest effect came from direct DNge054 inhibition of DNg100.** Forward suppression met the criterion in 16/16 reference sequences. The DNg100 pair averaged 91.125 spikes in air and 2.875 during strong odour, before applying the walking gate. The pair of DNbe003 cells dropped from 30.875 to 2.25 spikes. Correct steering occurred in 253/320 strong windows, but only 15 coincided with walking.

| Strong-cue arrivals omitted | Walking windows / 320 | Walking and correct direction / 320 | Restored A39 / 8 | Restored A42 / 8 | Decision |
|---|---:|---:|---:|---:|---|
| None | 22 | 15 | 0 | 0 | Baseline |
| Direct | 313 | 248 | 6 | 7 | Pass |
| Indirect | 64 | 50 | 0 | 0 | Fail |
| Both | 319 | 253 | 8 | 8 | Pass |

The direct omission missed the 70% spike threshold for 639002 in both sequences and 639005 in A39, despite 19–20 walking windows. Indirect omission increased DNbe003 output from 36 to 990 total spikes across runs, yet failed to restore forward activity by itself. Combined omission produced 2,432 forward spikes against 1,458 in air. That overshoot cautions against simply removing both pathways.

Inhibition rose and net signed contact mass fell in 16/16 sequences for each target pair. Severe excitation loss occurred in 0/16 for DNbe003 and 2/16 for DNg100, below criterion. Mean positive and inhibitory magnitudes changed from 35,812 and 30,311 to 43,939 and 71,437 for DNbe003, and from 77,390 and 48,088 to 42,732 and 71,243 for DNg100. Largest negative signed shifts into DNbe003 came from CB0543 (−20,909) and DNge054 (−18,878). For DNg100 the largest came from DNge054 (−40,011), followed by lost recurrent excitation (−14,172) and DNbe003 (−8,614). Units are contacts times spikes over one second, including arrivals during refractory periods.

All 16 reference reproductions matched archived signals. An early pre-cue check caught duplicate feedback from recorded and regenerated DNg100 spikes. Excluding recorded recurrence throughout resolved it. All 64 intact cell spike trains matched exactly and all interventions preserved pre-cue ticks. A CSV axis-name mismatch was corrected and the independent reference recount and source checks passed.

Steering was held fixed during replay. The results locate a candidate pathway in this model. They cannot establish that a freely moving fly will preserve steering, stop naturally or approach a reward. No intervention was applied to the full recurrent model.

In the [recovery environment](recovery.md), run cue_trace.py for seeds 639001–639008, then cue_report.py and pytest on cue_checks.py. [Individual paths](phase2-a48-paths.csv) · [Cell counts](phase2-a48-cells.csv) · [Source shifts](phase2-a48-shifts.csv)
