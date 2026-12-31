# A89 · Do isolated turn benefits survive continuous use?

## Plan before viewing A88 turn scores

Join all 43 A86 A81 forks to A88 by seed and reversal. Identify the three A81 sign gains from isolated smooth intervention. Require at least two of those gains in continuous A88, no more than one new sign loss on the other 40, and no loss of balance through those epochs to call the selected benefit retained. Report all 135 earlier A81 reversal signs against A88 by direction and whether the rule actually switched within the turn.

For each of 135 reversals, compare the earliest change of the A88 schedule with the first walking window in that epoch. Classify no switch, switched at first walking, or switched later. Separately count prior switches, distinguishing turns with an earlier phase change from identical prefixes. Check that pose and control trajectories agree until first intervention in each history. For the three isolated gains also compare A88 onset pose, prior phase and time of first switch. Report how many match both A86 physical starting pose and intervention timing, requiring position, heading and upright projection within 1e−7 and a single switch at the first walking sample from native phase. This is a partial pose check, not a full simulator state comparison. It cannot establish why later turns differ.

Record every loss and gain, including later effects without a current switch. No tuning or default changes. Use this analysis to decide whether timing, carryover or both need isolation.

## Result

**Transfer failed.** Two of the three isolated A81 gains also improved in A88 but three previously correct turns were lost on the 43-turn subset against at most one allowed. All were stable. The two retained gains were 657013 reversal 6 and 657015 reversal 8. Both began with a different body pose after four and five earlier switches respectively. The remaining case, 657014 reversal 1, began in the same pose but switched 450 ms after the first walking command. None of the three matched both initial pose and intervention timing.

| When the first switch occurred | Left turns | Left gains / losses | Right turns | Right gains / losses |
|---|---:|---:|---:|---:|
| First walking window | 19 | 1 / 0 | 2 | 0 / 0 |
| Later walking window | 36 | 4 / 3 | 44 | 0 / 2 |
| No switch during reversal | 12 | 1 / 1 | 22 | 0 / 4 |

Across all 135 reversals, nine losses and all six gains followed at least one earlier switch. Five losses occurred in turns without a current switch. Only three of the 135 turns matched the pose and timing screen. The first-walking group is strongly left-skewed. Timing and carryover both warrant attention. The table cannot distinguish their causal contributions.

[All turns](phase2-a89-turns.csv) · [Criteria](phase2-a89-gates.csv) · [Analysis](../experiments/06_autonomy/phase_transfer.py)
