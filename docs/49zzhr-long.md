# 49zzhr · Two hidden switches and two misleading omissions per history

## Plan before schedule generation

Run eight independent 24-walk histories, four starting on each odour. Start each with zero memory. Draw a random permutation of two permanent reward switches and two isolated omissions per history and a uniform feasible set of four event episodes from 5 through 21 with gaps ≥4. Randomize all four layout and sampling-order combinations once per odour per episode across histories. Use separate timing and sensory streams 521000 and 521001, distinct walk seeds 521101–521292 and check all published seed columns before committing. Never pass the schedule to the chooser. A switch changes the rewarded odour before that contact. An omission withholds all taste for that one visit regardless of choice. Score the designated odour even on omissions. No replacement or tuning.

Keep 49zzhp's 12 targets, calibrated reader, reset between walks, 0.6 trace carry and original weighted trio >60 within one second. Log the bilateral and CB0542-only alternatives. Verify every path, score, detector, signed update and continuity across events. Require all 192 chosen sources reached, minimum upright ≥0.8, perfect trio detection including 16 omissions and no score ties. Use two low-priority workers with disjoint checkpoints.

Behavior requires ≥20/24 correct in episodes 2–4, ≥28/32 correct immediately before events, ≥14/16 on omission visits and ≥14/16 on the next walk, with ≥13/16 correct on both visits together. At +2 and +3 separately require ≥14/16 correct for switches and omissions. Require both late walks correct for ≥12/16 events per kind with ≥6/8 per initial odour and ≥1/2 per kind per history. Report recovery by offset, first versus second event of each kind, all failures and episode totals. No requirement at switch onset or +1. Treat histories as the independent units. If behavior fails, locate the first failure and separate sensory errors from trace or reader effects. If it passes, test robustness to shorter event spacing. Native reward learning is still open.

## Results · passed all criteria

The eight histories reached the chosen source on all 192 walks, with minimum upright 0.9090, no ties and zero taste errors. All three detectors agreed including the 16 omissions. Only the trio updated memory. The fly reached the designated odour on 156/192 walks. This includes the hidden switch visits, when the new assignment had yet to produce feedback.

| Event | Before | At event | +1 | +2 | +3 | Both +2 and +3 |
|---|---:|---:|---:|---:|---:|---:|
| First switch | 8 | 0 | 0 | 8 | 8 | 8 |
| Second switch | 8 | 0 | 1 | 8 | 7 | 7 |
| First omission | 8 | 8 | 8 | 8 | 8 | 8 |
| Second omission | 8 | 8 | 7 | 8 | 8 | 8 |

Each row counts eight histories. The fly chose correctly on 5/8 opening visits and 24/24 subsequent acquisition walks in episodes 2–4. All 32 visits immediately before events were correct. All omissions occurred at the designated source and 15/16 were followed by a return. Both late choices were correct for 8/8 switches starting from histories assigned DM1 initially and 7/8 for DM4. Both groups scored 8/8 on omissions.

The 36 misses comprise three opening visits (histories 3, 5 and 7), all 16 switch visits, 15 first follow-ups after switches, history 0 episode 18 following an omission and history 5 episode 12 at +3 after the second switch. The sole correct +1 after a switch was history 4 episode 17. Scoring uses eight independent histories. Event windows are repeated observations. The brain and body reset between walks, with programmed memory carried forward. The minimum event gap was four walks. [49zzhs](49zzhs-collision.md) brings an omission closer to the switch.

Run experiments/05_learning/49zzhr_long.py with 0 and 1 in the body environment, then 49zzhr_score.py. [Schedule](49zzhr-schedule.csv) · [Walks](49zzhr-walks.csv) · [Event windows](49zzhr-events.csv) · [Criteria](49zzhr-gates.csv) · [Replay](49zzhr-replay.npz)
