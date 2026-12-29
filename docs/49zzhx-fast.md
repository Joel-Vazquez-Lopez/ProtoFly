# 49zzhx · Prospective rapid reversal with close omissions

## Plan before schedule generation

Run eight fresh 20-walk histories. Within each initial reward group of four, independently permute switch episodes 5–8 and 13–16. Randomize two histories per group to receive the first omission at switch +1 and the other two at +2. Reverse these offsets after the second switch, so each history has both delays. The assignment is hidden, including from the feedback rule. Balance layout and sampling order across the four histories per initial odour each episode. Use streams 523000 and 523001 and seeds 523101–523260. Verify disjointness and commit before simulation. Keep all histories including failures. Two disjoint low-priority workers.

Keep the 49zzhv detector and architecture, including 0.6 decay only on missing taste and 0.6 carry plus eligibility on reward. After explicit negative taste retain only the negative eligibility from the current visit. This is equivalent to zero older carry on that sensory outcome. At each switch repeat the next sniff with the earlier 0.6 carry rule on the identical incoming trace. Require score reconstruction and continuity for every walk and matched order, layout and seed for controls. No simulation label enters the update. Verify all paths, resulting traces, sensory classifications, and control scores.

Require all sources reached, ≥0.8 upright, no ties, perfect three-way classification, ≥20/24 correct during acquisition episodes 2–4 and ≥14/16 on the pre-switch visit. Require ≥14/16 at each of +1 through +4, ≥7/8 at +1 for each switch number and each omission delay, ≥14/16 correct on omissions and ≥13/16 on both omission and return with ≥6/8 for each delay and ≥1/2 per history. Require ≥12/16 correct throughout +1 through +4. Report conditional returns, misses and total outcomes. Separately require ≥4 gains net against the earlier next-choice control and two-sided exact sign-swap p ≤0.05 over eight paired history totals. Score even if the new choice precedes an omitted feedback event. This protocol tests simulated explicit negative taste, and does not establish a general solution to ambiguous lack of reward.

## Results · passed all behavioral and comparison criteria

All 160 walks reached the chosen source. Minimum upright was 0.9090. The classifier correctly distinguished 121 rewards, 23 negative tastes and 16 omitted tastes. No tie occurred. The fly made 137/160 correct choices overall, including 23/24 during acquisition in episodes 2–4 and all 16 pre-switch visits.

| Timing of omission | At switch | +1 | +2 | +3 | +4 | Correct on omission and return |
|---|---:|---:|---:|---:|---:|---:|
| +1 | 0/8 | 8/8 | 8/8 | 8/8 | 8/8 | 8/8 |
| +2 | 0/8 | 8/8 | 8/8 | 8/8 | 8/8 | 8/8 |

The fly visited the old source on every hidden switch and received negative taste. It reached the newly rewarded odour on the very next walk in all 16 cases and stayed correct for all four follow-ups in every history. When the omission came at +1, the fly first reached the new source without tasting its reward. All 16 omissions were followed by a return. Both switch numbers and both initial assignments scored 8/8 at each follow-up.

The earlier 0.6 carry rule scored 0/16 on matched first-follow-up decisions, a gain of two decisions in each of eight histories (paired two-sided p = 0.0078125). These controls were sniff-only trials starting from the same incoming state at the switch. They do not measure separate trajectories. The 23 misses comprise five first visits (histories 0, 1, 2, 3 and 6), all 16 switches and episodes 2 and 13 in history 6. [49zzhy](49zzhy-benchmark.md) compares a simple reference and examines the latter errors.

The negative taste panel explicitly signals a wrong choice and absence of stimulation signals omission. The rule uses sensory spikes to select the update, with no switch flag or target odour as an input. Given two odours, switching after negative feedback can solve this task. The result does not establish native learning or generalization to ambiguous rewards.

Run experiments/05_learning/49zzhx_fast.py with blocks 0 and 1 in the body environment, then 49zzhx_score.py. [Schedule](49zzhx-schedule.csv) · [Walks](49zzhx-walks.csv) · [Events](49zzhx-events.csv) · [Criteria](49zzhx-gates.csv) · [Replay](49zzhx-replay.npz)
