# 49zzgt · Can two right MBON07 cells support live reversals?

## Plan before simulation

Restrict the existing learned multiplier to the 1,355 KC pairs ending at right MBON07 roots 720575940628783363 and 720575940623381956. Verify that this is exactly the 49zzgj mask minus 49zzgo. Keep the 49zzgj eight histories, empty memories, three branches, two-spike feedback, episode resets and all calibrated score terms. Validate weights on each trial, identical first paths and neural observations, equal episode-two incoming traces, subsequent updates, score reconstruction and contact classifications. Use at most two low-priority workers in disjoint blocks.

Require all chosen sources reached, perfect taste classification and minimum upright ≥0.8. Require ≥20/24 acquisition, ≥7/8 last stable, ≥7/8 omission returns, ≥14/16 late per arm, ≥12/16 jointly correct late triples with ≥6/8 per initial reward and ≥1 per history. Strong retention additionally requires ≥23/24 acquisition and ≥15/16 triples. Report all early and late outcomes and first divergence against the 12-target baseline. Compare late triples per history to the complementary ten targets with a two-sided paired sign-swap test (p ≤0.05). Call the pair behaviorally sufficient only if every absolute gate passes. Report statistical superiority separately. A failure prompts a trace of first losses and reader terms before choosing another intervention. A pass requires independent reversal histories. This is a fixed engineered protocol, not a demonstration of native reward learning.

## Results · failed stability

All 156 walks reached the chosen source. Taste classification was correct on all 156, minimum upright was 0.9090, and all eight first walks, observations and second incoming memories matched 49zzgj. The flies chose the designated odour 132/156 times against 136/156 for the full 12 targets and 104/156 for the complementary ten. Acquisition reached 24/24 but the last stable choice fell to **6/8**, below 7/8. Both overall and strong retention therefore failed.

| Trial relative to event | Reward moved | Omitted once | Unchanged | All three |
|---|---:|---:|---:|---:|
| Event | 0/8 | 8/8 | 8/8 | 0/8 |
| +1 | 1/8 | 7/8 | 8/8 | 0/8 |
| +2 | 8/8 | 7/8 | 8/8 | 7/8 |
| +3 | 8/8 | 8/8 | 8/8 | 8/8 |

The three branches share the event decision before feedback. The omission column scores the previously rewarded odour. Late triples reached 7/8 for initial DM1 and 8/8 for DM4, with at least one per history. The pair beat the complementary ten on six histories and tied twice (15 versus 5 triples, exact paired p = 0.03125). These eight histories were reused from 49zzgj. This comparison does not establish equivalence to the full 12.

Six choices differed from baseline. The first differences were in the shared prefix for histories 2, 4 and 7, after omission for 0 and on both move and omission for 6. Five were losses and one was a gain. See [49zzgu](49zzgu-losses.md).

Run 49zv_taste.py in the body environment with `--block 0 --two-spike-events --pair-live` and again for block 1, with 49zzgj raw results available. Run 49zzgt_reversals.py to score both blocks. [Walks](49zzgt-results.csv) · [Paths](49zzgt-paths.csv) · [Replay](49zzgt-replay.npz) · [Changes](49zzgt-comparison.csv) · [Triples](49zzgt-triples.csv) · [Histories](49zzgt-histories.csv) · [Criteria](49zzgt-gates.csv)
