# A54 · Can steering reverse without a cue clock?

## Plan before analysis or simulation

Replay all 16 A51 neural histories (eight seeds, two orders) through the trained A52 body for seven seconds. Compare two prespecified symmetric engineering rules against the archived A52 original. Apply them from the first window through the last, including air and weak cues. The controller never receives time, trial identity, cue boundaries, stimulus labels, future spikes or expected direction. Each body window follows the corresponding completed 50 ms neural sample, as in A52. No changes to walking, target amplitude, gait or brain. Two low-priority workers maximum.

* Motor conflict. When the current clipped DNa02 target has opposite sign to the stored turn, use a 20 ms time constant for that window. Otherwise use the existing 100 ms filter. No reset.
* Sensory reversal. Use actual left and right receptor spikes per cell in the completed sample. When their sum is ≥1 and absolute normalized contrast is ≥0.40, register the dominant side. On the first such observation or a change from the last registered side, clear the stored turn once before the ordinary 100 ms filter. Retain the last registered side through ambiguous or silent windows. Never inject a steering direction.

The thresholds and time constants are hand-set. Check causal prefix invariance, mirror symmetry, all applied filter outputs, timing and finite poses. Record trigger windows and scores for every run. Compare requested yaw in both 500 ms strong epochs without lag correction. Require ≥3/4 previous right misses rescued, ≥11/12 previous right successes retained, ≥15/16 correct left turns and ≥14/16 correct second turns after reversal. Report margins ≥0.05 rad separately. Require all upright and pause checks, ≥15/16 strong advance and ≥15/16 final recovery, plus ≥6/8 full A52 passes per sequence using unchanged A52 criteria. Require median strong forward progress ≥90% of the original median. All gates required. If both pass prefer more full passes, then more correct second turns, then the motor-only rule. No retuning or default change. These replays cannot demonstrate navigation or generalization to fresh histories.

## Results

**The sensory rule passed all 11 criteria on this panel.** It corrected three of the four previously missed right turns and preserved all 12 previously correct ones. All 16 second turns after reversal went in the requested direction, each by at least 0.05 rad. The motor-only rule passed seven criteria and failed four.

| Measure | A52 original | Motor conflict | Sensory reversal |
|---|---:|---:|---:|
| Left turns correct | 16 | 16 | 16 |
| Right turns correct | 12 | 13 | 15 |
| Second turns correct | 13 | 14 | 16 |
| Left / right / second at ≥0.05 rad in requested direction | 16 / 11 / 12 | 16 / 13 / 14 | 16 / 15 / 16 |
| Upright | 16 | 16 | 16 |
| Physical pause | 16 | 11 | 16 |
| Strong forward progress | 15 | 15 | 16 |
| Final progress | 15 | 16 | 15 |
| Full passes by order, each out of eight | 6 / 5 | 4 / 4 | 7 / 7 |
| Median strong forward progress in mm | 11.30 | 10.38 | 12.62 |

Each column covers the same eight neural histories in two orders. The reversal is the second of the two turns in each run. Correct left or right yaw refers to the sign of body rotation within the corresponding half second.

### What drove the turns

Across the 16 sensory replays the controller cleared its stored steering value 32 times. The recorded receptor contrast crossed the rule's threshold at first strong stimulation and changed sign at reversal in every run (zero-based samples 30 and 40). No other samples triggered it. It received no schedule or direction label. It used the just-completed neural sample before advancing the corresponding body window. The original motor signal still determined turn direction. The motor-only rule shortened the filter time constant 138 times, missed three previous right failures and disrupted physical pauses in five histories despite identical walking commands.

### Two remaining misses

* A42 seed 639001 still turned left (+0.137 rad) on the first right cue. The subsequent left turn was correct. A53 found that its raw target pointed left during the walking windows.
* A39 seed 639007 turned correctly both ways but advanced 4.63 mm in the final second, below half its 9.58 mm pre-cue progress.

The sensory mechanism uses hand-set thresholds and a filter reset. It is an engineering candidate. The existing schedules all have identical transition times, so success here cannot establish robustness to irregular changes, different contrasts or noisy lateral signals. These are body replays of stored neural activity with no position-dependent sensory feedback. No claim of learned navigation or biological implementation. No production default was changed.

### Verification and reproduction

All 32 new traces passed prefix, timing, filter and finite-pose checks. Six tests passed across A51–A54, including mirror symmetry, causal prefix invariance and independent integration at each mechanical step. Run experiments/06_autonomy/reversal_gate.py with .venv-body/bin/python once per seed 639001–639008 and PYTHONPATH=src. Existing CSV files are skipped. Use .venv/bin/python for reversal_report.py and pytest on reversal_gate_checks.py. Verification uses the archived poses.

[All conditions](phase2-a54-summary.csv) · [Controller events](phase2-a54-events.csv) · [Pass criteria](phase2-a54-gates.csv) · [Body poses](phase2-a54-body.npz)
