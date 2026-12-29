# A14 · Do the matched streams themselves reach DNg75 unequally?

## Plan before analysis

Several A13 CL210_a IDs appear in the BPN target list. Map each of the 15 stimulated pairs to every signed DNg75 contact in each A06 history. Verify recorded spikes match tick for tick within each pair, a stronger requirement than equal population totals. For each stream sum the two cells' signed synapse counts by target and compare left to right. At the A13 first unequal arrival subtract the 18-tick delay and identify all contributing roots and streams, including any unpaired sources. Require all contributing roots to belong to stimulated pairs with identical emitted spikes and unequal combined projection onto DNg75 to attribute the first gap to direct projection asymmetry in both runs. Report direction independently. Make no claim about persistence.

## Results

All 15 pairs on each seed emitted identical spike trains within the pair. One pair accounted for the first unequal DNg75 arrival on each seed. All contributing roots belonged to that stimulated pair. The direct projection criterion passed.

| Seed | Stream (zero-based) | Paired emission | Arrival | Left / right signed contacts | Left excess in synaptic drive |
|---|---:|---:|---:|---:|---:|
| 620601 | 1 | 2.0 ms | 3.8 ms | 22 / 0 | 6.05 mV |
| 620602 | 3 | 6.9 ms | 8.7 ms | 25 / 23 | 0.55 mV |

These values are increments to the synaptic drive variable, not instantaneous voltage jumps. The matched BPN streams reached DNg75 unequally because their CL210_a projections differed. The first DNg75 spike nevertheless favoured opposite sides on the two histories. Removing CL210_a input in A13 left the later gap unchanged under fixed presynaptic activity. This is a local explanation for unequal input onset. Other paths may diverge earlier and the origin of sustained bias is unresolved.

[All paired roots, counts and projections](phase2-a14-summary.csv) · [Overview](autonomy.md)
