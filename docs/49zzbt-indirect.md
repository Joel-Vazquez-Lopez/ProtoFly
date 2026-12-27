# 49zzbt · Which nonstimulated cells provide selective positive drive?

## Plan before analysis

For both CB0573 cells compare late LB3c minus LB3d inputs on 49zzbp. Exclude both panels' stimulated cells from indirect source selection, counting any contribution from an unstimulated member of the other panel separately. Reproduce the signed remaining totals in 49zzbq. Rank positive direct predecessors by mean contact-weighted difference. Require a positive-weight edge, ≥1 spike mean difference, ≥7/8 positive pairs and ≥3/4 per initial reward. Apply the reciprocal screen. Report cell side, whether the source is the other CB0573, positive contacts from each panel and the fraction of all positive gains contributed by the strongest passing predecessor. Break ties by ascending ID.

Lock the highest-ranked passing source per side and test the same response rule on 49zzbs. Require a ≥50% share of positive gains in both cohorts before calling it dominant. If the opposite CB0573 is implicated, separate reciprocal amplification from feedforward drive before interpreting a pair as independent evidence. These are associations under recurrent activity.

## Results

Left CB0473 …290 led the positive indirect gains to both CB0573 cells in the discovery histories. Its rank and direction reproduced on the separate 49zzam histories. **It failed the individual 50% dominance threshold on both sides.** Right CB0473 …294 placed second at both targets in both cohorts. The leading sources are distinct from the readout cells.

| Cohort / target | Passing / reciprocal sources | Left CB0473 share | Right CB0473 share | Combined share |
|---|---:|---:|---:|---:|
| Discovery left | 10 / 10 | 37.7% | 32.1% | 69.8% |
| Discovery right | 7 / 10 | 44.1% | 36.5% | 80.6% |
| Replication left | 13 / 4 | 39.4% | 32.9% | 72.3% |
| Replication right | 8 / 6 | 45.3% | 36.8% | 82.1% |

Shares use positive mean gains among positive edges from sources outside both stimulus panels. All remaining totals reconciled. The unstimulated members of the opposite panel contributed zero. Five direct positive contacts from LB3c reached left CB0473. None reached right CB0473. Neither had positive contacts from the LB3d panel. Both cells passed in both cohorts. The combined hypothesis was selected on discovery data and locked before replication scoring. It passed the separate [pair intervention criteria](49zzbu-pair.md).

[Discovery](49zzbt-bp.csv) · [Replication](49zzbt-bs.csv). Run `.venv/bin/python experiments/05_learning/49zzbt_indirect.py` and repeat with `--repeat`. Columns d0 to d7 are LB3c minus LB3d spike counts in each history.
