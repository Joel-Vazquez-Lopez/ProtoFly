# 49zzgm · Matched right MBON07 comparison

## Plan before simulation

Freeze only the 682 KC connections to the other right MBON07, 720575940623381956. This was the second-ranked cell in 49zzgi. It shares type and side with the 49zzgk candidate and has similar input count and total baseline reduction. Its reader coefficient differs. Keep the 49zzgj histories, 10,106 other selected plastic connections, scaled baseline elsewhere, and the unchanged spike reader and two-spike feedback. Verify every multiplier, exact first episodes and paths, equal episode-two incoming traces, forks, scores, decisions and feedback updates. Use two low-priority workers on separate blocks and isolated archives.

Require all 49zzgj gates (minimum upright ≥0.8, perfect taste, acquisition ≥20/24, last stable and omission returns ≥7/8 each, ≥14/16 late per arm, ≥12/16 late triples, ≥6/8 per initial reward and ≥1 per history). Strong retention requires all gates plus ≥23/24 acquisition and ≥15/16 triples. Repeat the 49zzgk contribution test versus 49zzgj: perfect taste, all chosen sources reached, minimum upright ≥0.8 and either acquisition losses in ≥2 histories or late joint losses in ≥2 histories.

Compare per-history late triples against 49zzgk. Call the original freeze more disruptive descriptively only if this control retains at least two more triples overall, wins in ≥3 histories and loses in at most one. Report the exact two-sided paired sign-swap p on the sum of differences across eight histories and require p ≤0.05 for statistical support under exchangeability. Report overlap of late misses and first divergent decisions. These are matched repeated trials, not independent animals. If both freezes impair learning, test whether the frozen reader weights or altered spiking better explain the differences. No live parameter tuning.

## Results · behavioral gates passed, strong retention failed

All eight histories matched 49zzgj at the first episode and the start of episode two. The model verified the 682 frozen inputs and 10,106 remaining plastic pairs. Every trajectory reached the chosen source. Minimum upright was 0.9048. The two-spike rule classified all 156 contacts correctly. The old one-spike diagnostic would have made two errors.

| Outcome | 12 targets | First right MBON07 frozen | Second right MBON07 frozen |
|---|---:|---:|---:|
| Acquisition | 24/24 | 21/24 | 24/24 |
| Last stable | 8/8 | 8/8 | 8/8 |
| Omission returns | 8/8 | 7/8 | 8/8 |
| Late move / omit / stay | 16 / 16 / 16 | 12 / 13 / 12 | 16 / 14 / 16 |
| Joint late triples | 16/16 | 8/16 | 14/16 |
| Initial DM1 / DM4 triples | 8 / 8 | 4 / 4 | 8 / 6 |

The second freeze changed only two choices, both at +3 after omission in initial DM4 histories 1 and 3. Neither late miss or first split coincided with the first freeze. The two lost triples in separate histories meet the contribution criterion. They also leave the result one triple below strong retention.

Relative to the first freeze, five histories improved, one worsened and two tied. The six-triple difference passed the descriptive criterion. The two-sided sign test gave 40/256 = 0.15625 under exchangeability, short of the statistical criterion. These results do not establish that one cell is uniquely important. The calibrated reader and engineered reward detector remain in use.

Run both blocks as in [49zzgg](49zzgg-live.md) with `--freeze-peer` replacing `--restricted-targets` after 49zzgj. Score with 49zzgm_peer.py. [Trials](49zzgm-results.csv) · [Paths](49zzgm-paths.csv) · [Replay](49zzgm-replay.npz) · [Triples](49zzgm-triples.csv) · [Changes](49zzgm-comparison.csv) · [Histories](49zzgm-histories.csv) · [Gates](49zzgm-summary.csv)
