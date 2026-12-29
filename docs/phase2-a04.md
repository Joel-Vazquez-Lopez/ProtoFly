# A04 · What reaches left and right DNa02?

## Plan before analysis

Use the full-minute neuron counts in A01 and A02. Reconstruct the unlesioned default circuit with the original constructor. Check sorted root order, motor identity, total model connections and signed weights before projecting the counts onto every nonzero input to the two DNa02 cells. Retain all direct contacts including any self-edges. Report positive, negative and net signed synapse counts times emitted spikes on each side and aggregate by source type, preserving untyped inputs. Compare shared sources and side-exclusive sources. Rank types by the minimum left-minus-right net contribution across the two distinct withdrawal seeds. Report how much of the net gap remains after arithmetic subtraction of the leading type at fixed counts.

Require a positive net left excess on both withdrawal histories to say the imbalance is already visible at the direct inputs. Flag a type for follow-up only if it accounts for at least half the positive net gap on each withdrawal seed and has the same direction under sustained drive. No causal inference. Full-minute emitted counts include the last synaptic delay and omit arrival timing, conductance, reset and refractory effects. No rewiring.
