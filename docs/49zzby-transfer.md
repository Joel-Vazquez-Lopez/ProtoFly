# 49zzby · Would dropping right MBON09 scores transfer?

## Plan before analysis

MBON09 alone met the 49zzbx priority criterion in both phases. Zero both right MBON09 score coefficients with no refit. Keep every observed spike count, approach state and branch history fixed. Evaluate 49zzbw policy 1 as discovery including the affected trials. Test 49zzw, 49zzam and 49zzap policy 1 separately as retrospective transfer cohorts. Verify original scores to 1e-7 and original decisions exactly. Use first-slot tie resolution. Report per-odour accuracy for episodes 2–6, return accuracy by initial odour, late joint pairs by initial odour and minimum per history. Report all correct-to-wrong and wrong-to-correct changes.

Require ≥17/20 early choices per odour, ≥3/4 returns per initial odour, ≥6/8 late joint pairs per initial odour with ≥1 per history, no losses in any of the six odour-specific counts relative to baseline and at least one net gain in each cohort. Only passing all cohorts warrants a fresh live test. Otherwise retain the reader and localize the tradeoff. This screen reuses data and cannot predict changes to subsequent behaviour.

## Results

**Keep the original reader.** No cohort passed. All 37 wrong-to-correct changes favoured a right target (29 DM1, eight DM4). All 21 correct-to-wrong changes involved a left target (11 DM1, ten DM4). These counts include every recorded decision, including naïve and fork choices. Static reversal of a choice does not reconstruct the subsequent history.

| Cohort | Early DM1 / DM4 before → after | Return DM1 / DM4 | Late pairs by initial DM1 / DM4 | Gains / losses |
|---|---|---|---|---:|
| 49zzbw CB0573 | 16 / 20 → 18 / 20 | 2 / 4 → 3 / 4 | 4 / 5 → 5 / 7 | 7 / 3 |
| 49zzw | 18 / 20 → 17 / 18 | 3 / 4 → 3 / 3 | 7 / 6 → 8 / 8 | 8 / 6 |
| 49zzam | 14 / 20 → 17 / 20 | 3 / 4 → 3 / 4 | 5 / 7 → 4 / 8 | 9 / 6 |
| 49zzap CB0573 | 12 / 19 → 14 / 20 | 2 / 4 → 2 / 4 | 6 / 8 → 6 / 7 | 13 / 6 |

Counts per odour are out of 20 early, four returns and eight late pairs. Even in discovery the initial DM1 late score fell short of six. Next test [symmetric sampling](49zzbz-sniff.md).

[Decisions](49zzby-decisions.csv) · [Summary](49zzby-summary.csv). Reproduce with `.venv/bin/python experiments/05_learning/49zzby_transfer.py` using the four public replay archives.
