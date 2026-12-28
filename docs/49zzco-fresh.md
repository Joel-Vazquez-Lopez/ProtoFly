# 49zzco · Independent hidden reward events from empty memory

## Plan before generating schedules

Use eight new histories starting from zero learned trace. Keep the 49zzch proxy, update and body protocol unchanged. Randomly assign 6, 7, 8 and 9 stable episodes once per initial reward with stream 506000. Use stream 506001 for balanced permutations of four layout and sampling combinations per episode and per relative event offset within each initial reward, truncating shorter prefixes. Use neural seeds starting at 506101 spaced by 100 per history. Check all 92 distinct seeds against prior schedules and commit before simulation.

From each stable prefix branch into a hidden reversal, a single omitted reward with the target unchanged, and an unchanged control through +3. Use identical seeds and initial memories across arms. No earlier scheduled omission. This yields 156 physical trials. Do not select histories based on performance. Rebuild scores to 1e-7, choices, paths, stimulus and every update. Require exact pre-contact fork matches across arms and, when negative feedback matches, identical move and omission samples and paths through +1. Report how many such matched misses occur.

Require minimum upright ≥0.8, ≥95% contact classifications correct, all 24 fork classifications correct, ≥20/24 acquisition contacts on episodes 2–4, ≥7/8 correct final stable trials, ≥7/8 returns after omission, ≥14/16 late contacts per arm and ≥12/16 jointly correct late triples with ≥6/8 per initial reward and ≥1 per history. Report each offset and direction. Require every gate. If any fail, diagnose earliest errors before further runs. If all pass, prioritize replacing hand-set reinforcement. No assertion of immediate detection or native dopamine.

## Results

All gates passed on eight independent histories. The 156 trials are repeated measurements. All 24 acquisition choices and 8 final stable choices were correct. All paths reached the chosen source. Minimum upright was 0.909. Taste classifications were correct on 154/156 contacts including 24/24 at the fork. All eight move and omission histories matched through the next pre-contact decision and path.

| Offset | Move | Omit once | Stay | All three |
|---|---:|---:|---:|---:|
| 0 | 0/8 | 8/8 | 8/8 | 0/8 |
| +1 | 0/8 | 8/8 | 8/8 | 0/8 |
| +2 | 6/8 | 8/8 | 8/8 | 6/8 |
| +3 | 8/8 | 8/8 | 8/8 | 8/8 |

The omission score at zero records reaching the assigned source despite withheld sugar. Late triples were 8/8 from initial DM1 and 6/8 from initial DM4, with ≥1 per history. Both misses at +2 occurred when moving toward DM1. The proxy passed this protocol with the original hand-set reinforcement logic. [Error audit](49zzcp-errors.md).

Run both blocks as in [49zzch](49zzch-live.md) using `--fresh-events` and score with `.venv/bin/python experiments/05_learning/49zzco_fresh.py`.

[Schedule](49zzco-schedule.csv) · [Trials](49zzco-results.csv) · [Triples](49zzco-triples.csv) · [Paths](49zzco-paths.csv) · [Replay](49zzco-replay.npz)
