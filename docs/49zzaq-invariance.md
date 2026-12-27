# 49zzaq · Can the spike reader ignore position without using a side label?

## Plan before calibration

The matched 49zzao probe found similar leftward shifts for both odours, dominated by two right MBON09 terms. The earlier 49zzv side offset failed. Use only the historical 49zzy training archive (26 seeds, two training assignments, two sides, two odours) to estimate the mean left-minus-right count vector d on the 15 right MBONs. Report the two MBON09 contributions per odour and per historical bank. Use the fixed 49zzg right reader b and the population standard deviations s floored at one. Find the smallest change in standardized coefficients that sets the mean positional score difference to zero. Set b' = b − (b·d)(d/s²) / sum((d/s)²). Keep left coefficients zero. No side, assignment, target or layout at inference. No refitting or sign-based selection.

Hold out each historical bank in turn (6, 10, 10 seeds). Require pooled RMS of same-odour left minus right score to fall by ≥10%, no bank to worsen by >10%, and no decrease in total correct opposite-side historical choices for either target. Freeze full-bank coefficients before live-record evaluation. Report all outcomes even if the historical gate fails.

Evaluate 49zzw and 49zzam separately, plus the 40 matched 49zzao pairs. These are development observations. For each balanced cohort require ≥17/20 early decisions per odour, no loss per odour relative to the old reader, ≥3/4 returns per initial assignment with no net loss, ≥12/16 jointly correct late pairs, ≥6/8 by initial assignment, ≥1 per history and no fewer late pairs than originally. On 49zzao require at least 15/20 correct right DM1, ≥19/20 left DM1 and ≥19/20 per DM4 side. Ties fail.

For transfer use 49zzap policy 0 after its full audit, with identical balanced criteria and at least one net gain across early choices and late pairs. Initial partial worker logs from histories 0 and 1 were visible at planning. These are repeated decisions under the original policy. Require every gate before any live reader change. A failure leaves the existing reader untouched. The concurrent taste comparison remains independent of this analysis.

## Results before 49zzap completion

**Rejected for live use.** Holding out each calibration bank reduced pooled positional RMS from 0.485 to 0.387 (20.2%). Both MBON09 terms favoured the left in each bank for each odour. But cross-validated choices fell from 50 to 49 of 52 DM1 and from 51 to 50 of 52 DM4. The historical accuracy safeguard failed.

| Development comparison | Original | Projected |
|---|---:|---:|
| 49zzw early DM1 / DM4 | 18 / 20 | 17 / 19 |
| 49zzw late pairs by initial DM1 / DM4 | 7 / 6 | 8 / 8 |
| 49zzam early DM1 / DM4 | 14 / 20 | 15 / 20 |
| 49zzam late pairs by initial DM1 / DM4 | 5 / 7 | 5 / 8 |
| Swapped DM1 left / right | 20 / 11 | 16 / 15 |
| Swapped DM4 left / right | 20 / 20 | 20 / 20 |

Returns stayed at 3/4 DM1 and 4/4 DM4 on both cohorts. In the matched swaps the net right gain was exactly offset by the net left loss. Late improvements in replay do not establish closed-loop benefit.

[Coefficients](49zzaq-model.csv) · [Historical validation](49zzaq-history.csv) · [MBON09 terms](49zzaq-cells.csv) · [49zzw](49zzaq-49zzw.csv) · [49zzam](49zzaq-49zzam.csv) · [Swaps](49zzaq-layout.csv). Run `.venv/bin/python experiments/05_learning/49zzaq_invariance.py` for development scores. Use `--fit` to recreate the coefficients, and `--transfer` after 49zzap has been audited.

## Transfer

On [49zzap MN9 records](49zzaq-49zzap.csv), the projected reader increased early DM1 from 14 to 17/20 and DM1 returns from 2 to 3/4. It lost one early DM4 choice (19 to 18/20) and one late pair (14 to 13/16). DM4 returns stayed 4/4. The no-loss criteria failed. The projected reader remains rejected.
