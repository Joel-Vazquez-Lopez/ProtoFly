# A05 · Unequal wiring or unequal firing?

## Plan before analysis

Use the A04 edges and fixed full-minute counts for both withdrawal seeds and sustained drive. Within each annotated type and sign, measure total synapse count W and synapse-weighted mean presynaptic spike count F separately for left and right targets. For groups represented on both sides, decompose the signed input gap exactly into sign × difference in W × mean F and sign × mean W × difference in F. Keep untyped and one-sided groups in a separate unresolved term. Report those three terms, both totals and by type. Require reconstruction within 1e-6 count units for each history.

Call one component dominant only if it accounts for ≥60% of the positive total gap on each withdrawal seed, exceeds either other component in absolute magnitude on each, and is positive during sustained drive. Otherwise report mixed or unresolved. This is bookkeeping on grouped inputs. Differences in weighted firing can include different mixtures of cells. No assumption of paired homologues, no circuit modification and no causal inference.

## Results

The decomposition reconstructed all three gaps. Weighted firing passed the dominance rule.

| History | Total gap | Wiring | Weighted firing | Unresolved |
|---|---:|---:|---:|---:|
| Sustained | 3,190,622 | 489,448 | 2,618,373 | 82,801 |
| Withdrawal 620101 | 3,074,689 | 420,396 | 2,529,473 (82.3%) | 124,820 |
| Withdrawal 620102 | 3,041,189 | 420,777 | 2,493,674 (82.0%) | 126,738 |

For seed 620101, DNg75 supplied nearly equal synapse counts (79 left, 81 right), yet the weighted spike counts were 8,878 left and 151 right. Inhibitory CB0564 showed the opposite pattern (80 left, 4,961 right), further favouring left steering. Upstream wiring could still explain these firing differences. The percentages describe the input gap alone.

The next test should record the emergence of those differences with matched bilateral starting pulses and no continued drive. That would separate unequal stimulation from a bias that develops inside the circuit. Keep the existing decoder intact.

[By type and sign](phase2-a05-types.csv) · [Totals](phase2-a05-summary.csv) · [Overview](autonomy.md)
