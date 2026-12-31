# A84 · Does a previous extra step change the next turn?

## Plan before analysis

Use the complete A83 paired table. Several sign losses occurred in epochs without an added walking window. Each additional 50 ms of walking advances the 10 Hz gait by half a cycle. For every reversal without a current addition, compare the cumulative added samples before onset with the difference in stored gait time between A83 and A81. Require agreement within 1e−8 seconds. Require identical pre-intervention pose prefixes within 1e−7. Use every reversal and retain initial additions when calculating phase.

Separate unaffected prefixes, odd previous additions (opposite scheduled tripod) and positive even additions (same scheduled tripod after earlier changes). Compare loss rates among A81 correct turns and gain rates among A81 misses. Require at least ten baseline-correct trials in both exposed groups and a loss rate at least twice as high in the opposite group with at least three losses there for a descriptive association. Count sign changes during affected turns separately. A difference cannot identify gait phase as the cause because body states and prior exposure vary. No new controller, no additional tuning or simulation.

## Result

Stored gait offsets agreed with cumulative additions and pre-change poses matched. The association passed the descriptive threshold.

| Reversal group | Reversals | Lost among previously correct | Gained among previous misses |
|---|---:|---:|---:|
| Before any change | 23 | 0/15 | 0/8 |
| Extra walking in this reversal | 44 | 4/41 | 1/3 |
| Earlier additions, opposite tripod | 43 | 6/39 | 3/4 |
| Earlier additions, same tripod | 25 | 1/20 | 0/5 |

Among previously correct turns without a current addition, the opposite group lost 15.4% versus 5.0% in the same group after earlier changes. This is a 3.08-fold ratio based on only seven losses. The opposite group also gained three turns. This is an association with a different movement history. It measures scheduled phase, not actual supporting feet. It does not isolate a causal tripod effect.

[Turns](phase2-a84-turns.csv) · [Groups](phase2-a84-groups.csv) · [Analysis](../experiments/06_autonomy/step_phase.py)
