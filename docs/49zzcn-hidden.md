# 49zzcn · Matched hidden omission instead of a second reversal

## Plan before running

Use all eight existing 49zzcj forks as unannounced omission times independent of the earlier episode-five omission. Timing is inherited from the frozen schedule and histories are reused. These are matched controls, not an independent replication. At offset zero keep the stay target but withhold sugar once using the existing omission protocol. Restore normal reward at +1 through +3. Simulate all 32 physical trials with the original seeds and proxy. The matched move has normal unrewarded contact at zero. Test the prediction that the learner cannot distinguish the two before its next contact.

Require all fork sniff samples, paths and choices to match the archived move through +1 inclusive, with identical pre-choice traces at zero and +1. Verify stimulus zero and no panel drive at omission, subsequent correct stimulus, reconstructed scores within 1e-7, every choice, path, update and carried trace. Require all eight omitted contacts to be classified as empty, ≥29/32 correct taste decisions, minimum upright ≥0.8, ≥7/8 returns at +1 and ≥14/16 late successful contacts including ≥6/8 for each initial reward. Require all gates. Report all offsets against archived move and stay. If passed retain the rule and design independent timing validation. If failed isolate the earliest divergence. No fitting.

## Results

All gates passed. The fork samples, pre-choice memories, decisions and paths matched the reversal through +1. The first return therefore occurred before the learner had evidence distinguishing these conditions. At that return the omission branch received sugar again. The reversal branch experienced a second unsuccessful contact.

| Offset | Move | Omit once | Stay |
|---|---:|---:|---:|
| 0 | 0/8 | 8/8 | 8/8 |
| +1 | 0/8 | 8/8 | 8/8 |
| +2 | 8/8 | 8/8 | 8/8 |
| +3 | 8/8 | 8/8 | 8/8 |

The table measures visits to the designated source. At zero the omission arm received no sugar despite reaching that source. Each initial reward contributed 4/4 correct visits at every offset in this arm. All 32 classifications passed, including 8/8 withheld rewards. Minimum upright was 0.909. The other arms are from [49zzcj](49zzcj-second.md). [49zzco](49zzco-fresh.md) starts from new histories.

Run both blocks as in [49zzch](49zzch-live.md) using `--hidden-omission` and score with `.venv/bin/python experiments/05_learning/49zzcn_hidden.py`.

[Trials](49zzcn-results.csv) · [Paths](49zzcn-paths.csv) · [Replay](49zzcn-replay.npz)
