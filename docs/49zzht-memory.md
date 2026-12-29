# 49zzht · Does the negative update cause the missed return?

## Plan before analysis

For the eight 49zzhs omission points reconstruct eligibility and incoming trace. Verify rewarded and omitted outgoing traces equal 0.6 times the same incoming trace plus or minus the same normalized eligibility. Report projection onto that eligibility and trace norm. At the exact next seed, layout and order, rerun the sniff with four states in order: recorded reward, recorded omission, unchanged incoming trace and 0.6 times incoming trace with no new evidence. Require exact original score and neural matches on the first two. No walk or weight tuning. Keep the 12 targets and reader fixed.

Require ≥7/8 returns including ≥3/4 per initial reward with no ties to flag a candidate update for a live test. Prefer the existing decay with zero new evidence if both pass. Treat the absence of all taste as distinct from the negative taste panel only if a separate sensory-only gate can identify it without a schedule or label. Test that gate before deploying a change. If neither candidate passes, inspect margins and avoid a change.

## Results · both neutral controls passed

At each omission the memory aligned positively with the current eligibility vector. Its projection was 0.499 to 0.742. After the old negative update it was −0.701 to −0.555. With decay alone it stayed positive at 0.299 to 0.445.

| Next decision | Initial DM1 | Initial DM4 | Smallest correct-odour margin |
|---|---:|---:|---:|
| Rewarded | 4/4 | 4/4 | 0.02497 |
| Negative omission | 0/4 | 0/4 | −0.09240 |
| Memory held | 4/4 | 4/4 | 0.04476 |
| Decay only | 4/4 | 4/4 | 0.00115 |

Both original conditions reproduced all observations and scores. No tie occurred. This is a controlled second decision with the same input seed, not a physical return. Decay alone passed by a small margin in one history. It was preferred in the plan because it retains the existing carry factor. [49zzhu](49zzhu-presence.md) checks whether the sensory signal can identify when to use it.

Run experiments/05_learning/49zzht_memory.py with blocks 0 and 1 in the body environment, then argument score. [Decisions](49zzht-decisions.csv) · [Summary](49zzht-summary.csv) · [Replay](49zzht-replay.npz)
