# A04 · What reaches left and right DNa02?

## Plan before analysis

Use the full-minute neuron counts in A01 and A02. Reconstruct the unlesioned default circuit with the original constructor. Check sorted root order, motor identity, total model connections and signed weights before projecting the counts onto every nonzero input to the two DNa02 cells. Retain all direct contacts including any self-edges. Report positive, negative and net signed synapse counts times emitted spikes on each side and aggregate by source type, preserving untyped inputs. Compare shared sources and side-exclusive sources. Rank types by the minimum left-minus-right net contribution across the two distinct withdrawal seeds. Report how much of the net gap remains after arithmetic subtraction of the leading type at fixed counts.

Require a positive net left excess on both withdrawal histories to say the imbalance is already visible at the direct inputs. Flag a type for follow-up only if it accounts for at least half the positive net gap on each withdrawal seed and has the same direction under sustained drive. No causal inference. Full-minute emitted counts include the last synaptic delay and omit arrival timing, conductance, reset and refractory effects. No rewiring.

## Results

The model reconstruction matched all 3,732,460 directed edges by count. The signed weights and motor identities passed for 370 left and 386 right nonzero input edges. Of these sources, 27 reached both cells. The first scoring attempt encountered a pandas method name collision with the repeat column. Explicit column indexing fixed it without changing inputs or criteria.

| History | Left net | Right net | Gap | Shared contribution to gap | Gap without DNg75 at fixed counts |
|---|---:|---:|---:|---:|---:|
| Sustained | 3,365,932 | 175,310 | 3,190,622 | −68,581 | 2,490,607 |
| 620101 withdrawal | 3,322,106 | 247,417 | 3,074,689 | −86,327 | 2,385,558 |
| 620102 withdrawal | 3,311,965 | 270,776 | 3,041,189 | −92,863 | 2,346,123 |

All entries use signed synapse counts multiplied by emitted spikes. The left cell had both greater positive input and less negative input. Shared sources slightly opposed the gap. DNg75 led the rankings at 22.4% and 22.9%, followed by CB0564 and DNae005. No type cleared 50%. Subtraction leaves recurrent firing unchanged by construction and cannot predict an ablation.

[Input edges](phase2-a04-inputs.csv) · [Signed totals](phase2-a04-summary.csv) · [All types](phase2-a04-types.csv) · [Decomposition](phase2-a05.md)
