# 49zzcr · Are isolated bilateral spikes ambiguous?

## Plan before analysis

Use the proxy arm of 49zzch and 49zzci, plus 49zzcj, 49zzcn and 49zzco separately. Audit every archive. For each, report sugar and non-sugar counts, exact (1,1) collisions with sugar, extrema of the smaller bilateral CB0573 count and false positives and negatives for the current gate and a single candidate requiring at least two spikes per side. Count omissions as non-sugar and exclude timeouts explicitly. No other threshold search. Check exact overlap of observed bilateral count pairs across labels.

Advance to independent validation only if the candidate eliminates both known 49zzco false alarms without introducing any missed sugar contacts in any archive and without creating any false positives. Otherwise reject. These are retrospective contacts, including repeated histories, with no claims about changed trajectories. The candidate was motivated by the two errors. If it passes, freeze a new schedule before running live. Keep the existing default unchanged.

## Results

The candidate passed retrospectively. The smaller of the two CB0573 counts ranged from a minimum of 12 on sugar to a maximum of 1 on non-sugar across the five archives. No exact count pair appeared under both labels within any archive. No timeouts occurred. The two-spike rule removed both 49zzco false alarms and introduced no errors. Counts below include repeated measurements.

| Archive | Sugar / other | Minimum on sugar | Maximum on other | Errors before / after |
|---|---:|---:|---:|---:|
| ch | 92 / 24 | 12 | 0 | 0 / 0 |
| ci | 91 / 25 | 12 | 0 | 0 / 0 |
| cj | 60 / 16 | 13 | 0 | 0 / 0 |
| cn | 24 / 8 | 18 | 0 | 0 / 0 |
| co | 127 / 29 | 13 | 1 | 2 / 0 |

Run `.venv/bin/python experiments/05_learning/49zzcr_counts.py`. [Counts](49zzcr-counts.csv) · [Prospective validation](49zzcs-validation.md)
