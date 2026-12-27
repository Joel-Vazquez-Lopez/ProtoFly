# 49zzy · Does a population retain reward information?

## Plan before calibration or analysis

Run the downstream comparison if any motor route fails 49zzx. Single-cell signs can fail while joint activity remains informative. Before seeing these outcomes, fit a separate linear score for each named population solely on historical half-strength 49za, 49zl far and 49zq far data (26 seeds, both local assignments, layouts and odours). Training labels are +1 for a match to the trained odour, −1 otherwise. Use the 49zh ridge rule with population standard deviations floored at one and penalty 10. Historical training changed the KC connections by a different rule. These scores are diagnostics of transfer, not proof of information loss or controllers.

Use (1) the 30 target MBONs, (2) only the three leading right MBONs, (3) the distinct intermediate cells on the 12 motor paths, (4) the four motor cells, (5) intermediate cells on the 20 historical paths and (6) their distinct descending endpoints. Include each intermediate once, excluding sources and endpoints within each family. Freeze coefficients before evaluating scores on fresh records.

In late paired trials compare the same odour's score when rewarded and unrewarded. Require strict positive change in ≥12/16 per odour and ≥5/8 per side per odour. Also require correct target score comparisons on ≥17/20 episodes 2–6 per odour and ≥12/16 late pairs with both choices correct. Ties fail. Report each criterion and the number of unchanging responses. Neither a fitted score nor a weak transfer result establishes what the animal uses.

## Conditional reader diagnosis

If any DM1 errors with positive drive occur, use the largest mean opposing right-side contributor across those errors as a diagnostic only. On the same 26 historical seeds count changes in correct choices after zeroing that one coefficient in the frozen 49zzb right score. Require a strict gain for DM1, no loss for DM4 and no reduction on either layout within either odour. Require ≥2 additional correct DM1 choices on 49zzw episodes 2–6 without fewer correct DM4 choices, fewer correct immediate returns or fewer late paired wins. This is post-selection on fresh errors. Do not advance to a live replacement from this screen alone.

## Results

No frozen population passed. The three right MBONs came closest. Both odours had 18/20 correct comparisons and 15/16 late pairs were jointly correct. DM1 improved in 15/16 same-odour comparisons (8 left, 7 right). DM4 improved in 11/16 (5 left, 6 right), one short. There were no unchanged paired scores. The four motor cells yielded 9/20 DM1, 14/20 DM4 and 9/16 late pairs. The [full table](49zzy-population.csv) includes all six populations. These are transfer tests of particular linear scores.

Right MBON07 ending 363 opposed the two primary DM1 misses most on average. [Omitting its coefficient](49zzy-omission.csv) left historical DM1 at 50/52. On 49zzw, DM1 fell from 18 to 13 correct, DM4 from 20 to 19, and late pairs from 13 to 10. Returns stayed at seven. Keep the cell. See the [reproduction commands](49zzw-balanced.md). Historical fitting used experiments/05_learning/49zzy_fit.py before evaluation.
