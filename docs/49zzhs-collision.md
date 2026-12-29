# 49zzhs · What if the newly discovered reward is missing?

## Plan before analysis

Branch each 49zzhr history at +2 after its first hidden switch. This was the first successful approach to the new odour in all eight histories. Use the actual incoming memory, same next four seeds, layouts and sampling orders and the same new reward throughout. Override later events in both branches. In one branch deliver normal feedback throughout. In the other withhold all taste only at the first successful approach. This creates a two-walk event separation. Reuse 16 original normal walks for offsets 0 and 1 from this branch point. Simulate the remaining two normal walks and all four omission walks per history, 48 new walks total. No schedule generation or tuning. Require equal approach, path, scores, observations and memory before the manipulated taste. Check continuity including branch boundary. Two disjoint low-priority workers.

Require all contacts reached, ≥0.8 upright, no ties and perfect trio classifications. Require control ≥7/8 correct at each of the three following walks. For robustness require ≥7/8 immediate returns after the misleading omission, ≥7/8 correct separately at +2 and +3 after omission, and ≥6/8 correct at both late walks with ≥3/4 per initial reward. Report paired gains and losses and exact two-sided sign-swap p for immediate returns. Histories are reused and conditioned on previously observed success. If immediate return fails, trace memory before and after the omission and compare identical next samples with no feedback update before choosing any change.

## Results · failed immediate return

Both branches arrived at the newly rewarded odour in all eight histories with identical incoming memory, observations, path and choice. With reward present, 8/8 returned on the next visit. With that one reward withheld, **0/8 returned**. Eight paired losses and zero gains give a two-sided exact p of 0.0078125. These are matched branches on the original histories.

| Walk relative to first new reward | Present | Omitted |
|---|---:|---:|
| At visit | 8 | 8 |
| +1 | 8 | 0 |
| +2 | 8 | 8 |
| +3 | 8 | 7 |

The only additional miss was history 3 at +3. All 48 new walks reached their choices and all classifications were correct. Minimum upright was 0.9090. No ties occurred. The other 16 control walks come from the verified 49zzhr prefix. The default update applied negative evidence when the expected taste was missing. [49zzht](49zzht-memory.md) tests its effect.

Run experiments/05_learning/49zzhs_collision.py with 0 and 1 after the original 49zzhr checkpoints, then 49zzhs_score.py. [New walks](49zzhs-walks.csv) · [Pairs](49zzhs-paired.csv) · [Criteria](49zzhs-gates.csv) · [Replay](49zzhs-replay.npz)
