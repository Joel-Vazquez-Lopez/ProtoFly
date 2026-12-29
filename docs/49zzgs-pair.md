# 49zzgs · Are the two right MBON07 targets enough for the next choice?

## Plan before schedule generation

Use 16 empty-memory histories with 49zzgq balancing, stream 518000 and 32 distinct neural seeds starting at 518101. Check disjointness against published seed columns and commit the schedule before simulation. After a single physical approach and taste contact, compare four episode-two sniff decisions with identical starting trace, seed, order and layout. Allow plasticity at the 12-target baseline (10,788 pairs), the two right MBON07 targets alone (1,355), the other ten (9,433), or nowhere (0). Keep the calibrated reader, two-spike feedback and scaled baseline. Verify every mask, weight, first path, update and score. Replay the original four 49zzgq controls before new trials. Use two low-priority workers on separate histories.

Require every first approach to reach its choice, minimum upright ≥0.8, perfect taste classification and ≥14/16 correct baseline decisions with ≥7/8 per initial reward. For one-step sufficiency require the pair alone to reach ≥14/16, ≥7/8 per initial reward, no more than two fewer correct than baseline and at least four more than no plasticity. Report exact two-sided paired sign-swap p versus no plasticity and require p ≤0.05 for statistical support. Report each group's rewarded-minus-alternative margin, ties and outcomes after rewarded versus unrewarded contacts. For prospective confirmation of 49zzgr require the ten-target control to reduce the baseline margin in ≥12/16 including ≥5/8 per initial reward, positive mean loss and two-sided sign-swap p ≤0.05. Report the two primary p values separately and apply Holm adjustment for joint claims.

If the pair passes behavioral criteria, test it through live reversal histories. If it misses, decompose the changed margins into pair, other MBON and KC contributions. The 16 second decisions do not include a second walk or test native reinforcement.

## Results · behavioral sufficiency passed, comparison to no learning inconclusive

All 16 walks reached the chosen source. Minimum upright was 0.9090, all first-contact classifications were correct and ten encounters were rewarded. Four archived controls matched before simulation. Each second choice used the same incoming trace across conditions.

| Plastic targets | Correct | DM1 | DM4 | After reward | After no reward | Mean margin |
|---|---:|---:|---:|---:|---:|---:|
| All 12 | 16/16 | 8/8 | 8/8 | 10/10 | 6/6 | 0.07988 |
| Two right MBON07 | 15/16 | 7/8 | 8/8 | 10/10 | 5/6 | 0.06080 |
| Other ten | 14/16 | 7/8 | 7/8 | 9/10 | 5/6 | 0.03218 |
| None | 9/16 | 3/8 | 6/8 | 6/10 | 3/6 | 0.01335 |

The pair gained seven correct decisions and lost one compared with no plasticity. The net six met the behavioral criteria but missed statistical support (paired p = 0.0703125, unchanged after Holm adjustment). No ties occurred. The baseline margin exceeded the ten-target margin in all 16 histories by 0.04770 on average (two-sided p = 0.0000305, Holm p = 0.0000610). This prospectively confirms the 49zzgr margin effect on new histories. These tests use an engineered update and only the first walk. [49zzgt](49zzgt-reversals.md) tests live repeated behavior.

Run both blocks of 49zv_taste.py with `--two-spike-events --pair-only` using the body environment. Run 49zzgs_pair.py for scoring. Replay order is first encounter, 12 targets, two targets, ten targets and no plasticity. [Schedule](49zzgs-schedule.csv) · [Replay](49zzgs-replay.npz) · [Trials](49zzgs-trials.csv) · [Summary](49zzgs-summary.csv) · [Tests](49zzgs-gates.csv)
