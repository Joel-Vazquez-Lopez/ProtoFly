# A29 · Which excitation goes missing?

## Plan before analysis

Use the A28 arrival histories. Compare the 1 s from 0.5–1.5 s with the last 1 s. Rank annotated excitatory source types by their minimum decrease in positive arriving synapse × spike count across the two seeds. Require exact A28 positive totals. Select the smallest prefix of the named ranking with positive decreases on both histories that accounts for at least 50% of lost positive mass on each, or report failure. In fixed-input DNg100 replay replace only these sources’ final arrivals with their own pre-odour arrivals at the same relative ticks. Test this alone and with the A28 DNge054 omission. Preserve prior activity. Require A28 recovery on both histories (≥16 walking windows and ≥70% pre-odour spikes) to flag sufficiency. This is diagnostic replay of recorded events, never an input for the behaving fly.

## Results

All control totals reproduced. The two selected types were DNg100 itself and DNbe003. They accounted for 24,120 of 31,316 and 15,988 of 17,634 lost positive contact × spike units. Restoring those streams alone gave 22 and 15 forward spikes and four walking windows each. With DNge054 omitted, replay recovered 97 and 64 spikes, with 20 and 18 walking windows. Only the combination passed.

This counterfactual supplies the walking pair's own past spikes as input. Loss of that stream could be a consequence of stopping. A live recurrent pair is needed to test restart without injecting its recorded output.

[Ranking](phase2-a29-rank.csv) · [Results](phase2-a29-summary.csv)
