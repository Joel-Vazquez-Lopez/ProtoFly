# 49zzbd · Are opposing inputs shared across silent positive sources?

## Plan before analysis

Use the 240 distinct opposed 49zzbc sources and all eight original sugar and empty recordings. For each sugar window sum absolute negative contact-weighted spike counts by presynaptic root. Identify the largest negative contributor averaged across histories per source. Require at least half the total negative count product on ≥7/8 histories to label a root dominant for that source. Handle zero denominators as failures. Count distinct sources and distinct PAM targets reached by each dominant root, separately by hemisphere. Verify negative totals against 49zzbc. Also report empty-contact shares and whether the same inputs dominate in both conditions. This selected population excludes modified KC outputs.

Call a shared concentrated pattern only if one root dominates at least 24 distinct sources reaching at least 14 distinct PAM targets. Otherwise report distributed recruitment. Preselect no cell based on its name. For the strongest root by source count, breaking ties by target count then ascending root ID, report the impact of subtracting its measured contribution on net input in the fixed records. No circuit intervention, inference to spikes or behavioural change. Use concentration and selectivity to decide whether to test shared or distributed inputs with event-level recordings.

## Results

**Two roots passed the concentration criterion.** Both were annotated APL. Of 240 opposed sources, 189 had a dominant input on sugar, 193 on empty and 189 the same dominant input on both. No window had a zero denominator. No other root dominated more than six sources.

| Dominant input | Sources left / right | PAM targets left / right | Mean negative share sugar / empty |
|---|---:|---:|---:|
| Left APL …622 | 89 / 0 | 38 / 21 | 96.0% / 96.0% |
| Right APL …001 | 0 / 74 | 22 / 41 | 97.6% / 97.6% |

Across both roots the 163 sources included 158 Kenyon cells and reached 88 distinct PAM targets. The two sets of targets overlap. Mean shares average each source equally across all eight histories. The same 163 sources also met the dominance rule on empty contacts.

For left APL (720575940624547622), subtraction on its 89 dominated sources changed positive net counts from 0 to 670/712 sugar observations and 0 to 671/712 empty observations. Including every source receiving its input gave the same numerators over 752 observations per condition. This arithmetic removes measured negative contact products while freezing all upstream spikes. The near-equal totals give no reason to infer sugar selectivity or predict firing. Keep APL intact. The [event-level plan](49zzbe-apl.md) asks whether timing preserves discrimination that the totals cannot show.

[Distinct reach](49zzbd-reach.csv) · [Per-source shares](49zzbd-inputs.csv) · [Subtraction](49zzbd-effects.csv). The share file includes all active negative contributors and one largest sugar contributor per source (ascending ID breaks ties). Reproduce with `.venv/bin/python experiments/05_learning/49zzbd_convergence.py` using 49j, the local annotations and all eight 49zzah archives.
