# A84 · Does a previous extra step change the next turn?

## Plan before analysis

Use the complete A83 paired table. Several sign losses occurred in epochs without an added walking window. Each additional 50 ms of walking advances the 10 Hz gait by half a cycle. For every reversal without a current addition, compare the cumulative added samples before onset with the difference in stored gait time between A83 and A81. Require agreement within 1e−8 seconds. Require identical pre-intervention pose prefixes within 1e−7. Use every reversal and retain initial additions when calculating phase.

Separate unaffected prefixes, odd previous additions (opposite scheduled tripod) and positive even additions (same scheduled tripod after earlier changes). Compare loss rates among A81 correct turns and gain rates among A81 misses. Require at least ten baseline-correct trials in both exposed groups and a loss rate at least twice as high in the opposite group with at least three losses there for a descriptive association. Count sign changes during affected turns separately. A difference cannot identify gait phase as the cause because body states and prior exposure vary. No new controller, no additional tuning or simulation.
