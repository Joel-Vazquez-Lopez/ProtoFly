# 49zzcx · Which inputs dominate CB0631?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Reconstruct the signed count-weight totals in every 49zzcw window from individual unmodified presynaptic sources. Preserve missing cell types as untyped. Require exact agreement on total positive and negative drive. Rank sources by mean negative magnitude on LB3c separately for each cohort. Name a dominant single source only if the same root contributes ≥50% of negative magnitude in both cohorts. Report the top three sources and their shares on LB3d. Remove only the leading first-cohort negative source from the arithmetic totals and report remaining negative net windows per panel. Also rank non-detector inputs by mean opposing change between LB3c and LB3d. This arithmetic exclusion cannot establish inhibition in the simulation. If the single source dominates and exclusion reverses mean net sign in both sugar cohorts, prioritize an explicit matched neural intervention. Otherwise inspect voltage before changing the graph.

## Results

No single source met the 50% criterion. Excluding the leading left LHCENT1 arithmetically left negative net totals in all 32 windows. The two LHCENT1 sources together supplied about half the negative magnitude on both panels. There is no evidence here that silencing either would restore selective firing.

| Source | 49zzbp LB3c / LB3d | 49zzbs LB3c / LB3d |
|---|---:|---:|
| Left LHCENT1 | 29.32% / 29.06% | 28.48% / 27.71% |
| Right LHCENT1 | 22.44% / 22.42% | 22.66% / 22.49% |
| Left LHAV4a4 | 6.60% / 6.51% | 6.50% / 6.57% |

The largest opposing panel difference came from left AN_GNG_30 (720575940655014049). This was a loss of positive input. Its mean contribution was zero on LB3c and +298.375 or +391.375 on LB3d. The corresponding CB0573 gains were +301.750 and +281.125. A voltage recording is needed to resolve timing.

[Source contributions](49zzcx-sources.csv) · [Rankings](49zzcx-summary.csv). Run `.venv/bin/python experiments/05_learning/49zzcx_competition.py`.
