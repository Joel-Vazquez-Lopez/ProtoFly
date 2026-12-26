# 49zg · Where does right-source DM1 weaken?

## Plan before relay analysis

Use the three frozen two-edge 49zc routes ending at left descending cells. For each stage report intact 49zc matched-minus-opposite means in each odour and source condition. Compare right-source DM1 against the other three conditions. Predefine a weak stage as an absolute mean below two spikes or a sign reversal relative to the average of the other three. Localise the first weak stage only if the other three means at that stage agree in sign and reach two spikes each. Otherwise label the stage inconclusive. Require every earlier stage to pass all four conditions for a clean localisation. These are exploratory hand-set comparisons using the same seeds that suggested the question. Do not infer transmission from a shortest route, or claim that a weak source causes the downstream result.

### Zero-mean diagnostic specified after seeing the means

For each zero-mean stage, check whether baseline and both assignments produced zero spikes in every trial. Label silent only if the maximum is zero. Otherwise report the maximum and count pairs with unequal totals. Identical counts cannot exclude timing changes.

## Results · 26 December 2026

**No clean localisation.** None of the three structurally nominated routes showed a consistent count change at its starting MBON. The two routes from MBON05 had identical source totals across reward assignments in all 40 pairs, with at most one spike per trial across all 120 recordings. AOTU063a had the same maximum and pair equality. MBON21 and CRE100 were silent throughout the counted interval, ruling out spiking through that route during the memory update. MBON33 did change, with DM1 left/right differences of −6.0/−1.7 and DM4 left/right differences of −6.9/−1.0. Both right means were weak.

This explains why the anatomical routes in 49zc cannot be treated as evidence of transmission. A subsequent search should start with active MBONs and require a changing relay before testing an edge. Verify on fresh seeds. Run `.venv/bin/python experiments/05_learning/49zg_relays.py` for the [stage table](49zg-test.csv) and silence checks.
