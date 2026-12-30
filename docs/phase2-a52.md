# A52 · Do low-count walking commands move the body?

## Plan before analysis or simulation

Use all 16 A51 seven-second spike histories (eight seeds, both orders). Recount 50 ms DNg100 totals, raw DNa02 targets and walking. Verify exact A51 walking, joint steering and pause counts. Split strong-cue walking into ≥4 spikes (start-capable), 2–3 spikes (maintenance only) and <2 (one low window tolerated). Call persistence a substantial contributor if ≥25% of active strong windows have <4 spikes and ≥12/16 histories contain such windows. Compare with pre-cue air. This tests the decoder, not the cellular cause of reduced firing.

Replay all 16 streams through the existing trained NeuroMechFly gait from the same reset and warmup. Compare the original gate against a diagnostic memoryless ≥4-spike gate on each stream (32 runs, two low-priority workers maximum). Keep raw steering, 100 ms filter, binary gait drive, body parameters and sequence timing unchanged. No neural or sensory feedback from body position. Verify 140 command windows, time, turn and finite poses. Use planar thorax increments at 50 ms, projected onto midpoint heading for signed forward progress. Report path length, displacement and signed progress. Test strong-cue yaw separately in each 0.5 s half, positive for left-high, negative for right-high, with no lag correction.

For each original run require minimum sampled upright component ≥0.8, strong forward progress ≥1 mm and ≥50% of positive pre-cue progress, both strong yaw signs correct, path during the last 0.5 s before withdrawal ≤20% of half the pre-cue one-second path, and final second forward progress ≥50% of pre-cue. Require ≥6/8 full passes in each sequence. Report individual failures. Call gate memory mechanically helpful only if strong forward progress exceeds memoryless in ≥12/16 pairs and the median paired gain is ≥0.5 mm. Keep thresholds fixed. No controller change, target, reward or approach claim.

## Results

**The walking rule's memory helped physical progress. The combined physical test missed by one run in the reversed sequence.** The original gate passed 6/8 in A39 and 5/8 in A42. The memoryless control passed 2/8 and 1/8.

![Paired forward progress and requested turn angles across all 16 histories](phase2-a52-movement.png)

### How walking persists

Of 267 active strong windows, 105 had ≥4 forward spikes, 117 had 2–3 and 45 had fewer than two. The last two groups account for 60.7% of active windows, with contributions in all 16 runs. In pre-cue air the corresponding counts were 188, 76 and 48 of 312. The gate can continue walking at 2–3 spikes and tolerates a single low window. The trained gait receives the same binary drive in all three cases. This explains sustained commands at lower counts without explaining the cellular origin of the lower firing rate.

### Physical motion

During the strong second, median signed forward progress was 11.30 mm with the original gate versus 3.96 mm with the control. The original gate gained distance in all 16 pairs, with a median paired gain of 6.98 mm. Its median strong path length was 13.19 mm and endpoint displacement was 12.20 mm. These comparisons include the effects of earlier gate decisions on body state.

| Original gate | A39 / 8 | A42 / 8 |
|---|---:|---:|
| Upright | 8 | 8 |
| Strong forward progress | 8 | 7 |
| Both turns correct | 7 | 5 |
| Physical pause | 8 | 8 |
| Final progress | 7 | 8 |
| All criteria | 6 | 5 |

All 16 left turns and 12/16 right turns had the requested sign. A39 seed 639003 and A42 seeds 639001, 639002 and 639006 turned left during right cues. Three misses followed a left cue. A42 seed 639001 also advanced only 4.36 mm against a 4.78 mm threshold. A39 seed 639007 advanced 4.772 mm in the final second against a 4.788 mm threshold. The minimum sampled upright component was 0.888. Median pause path was 0.35 mm and median final forward progress was 8.69 mm.

These are simulated body replays of scheduled neural histories. Position never changed sensory input. The test does not show reward learning or autonomous odour approach. The main follow-up is to localize the right-turn misses between neural target, filtered command and body rotation. No default changes.

### Verification and reproduction

All 32 pose traces passed timing, steering and finite-value checks. Three tests passed across gait_checks.py and bilateral_checks.py, including independent angle and progress reconstruction. With PYTHONPATH=src run experiments/06_autonomy/gait_replay.py using .venv-body/bin/python once per seed 639001–639008 with the trained 42c gait. The runner skips existing CSVs. Use .venv/bin/python for gait_report.py and gait_figure.py in the same directory. The checks use the archived poses.

[All runs](phase2-a52-summary.csv) · [Paired gains](phase2-a52-paired.csv) · [Decision criteria](phase2-a52-gates.csv) · [Body poses](phase2-a52-body.npz)
