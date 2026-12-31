# A101 · Does the cancellation gap persist during walking?

## Plan and pass criteria before analysis

Use the A100 archive unchanged. Compare walking-command time and its share of gross leg impulse between misses and correct turns. Also split cancellation by command state. A stop command can include residual physical motion. For a state to be evaluable require at least 100 ms in it and positive gross impulse. Count exclusions. Use medians across reversals, with side and within-history checks as in A100.

Test a walking exposure deficit (correct minus missed walking fraction ≥0.15) and a walking-only cancellation excess (miss minus correct ≥0.05, chosen to retain most of A100's 0.059). Each requires a positive gap on each side and in ≥75% of ≥8 informative histories. Report stop-only gaps descriptively. For each miss also pair to the correct turn on the same side and in the same history with closest walking fraction within 0.10, breaking ties by closest duration then lowest epoch. Allow reuse and report it. Require ≥12 matched misses across ≥8 histories, both sides represented, median paired excess ≥0.05, positive on both sides and ≥75% of matched histories by median to support persistence after matching. Insufficient coverage is inconclusive.

Verify the gross-impulse weighted recombination of state cancellation reproduces every whole-turn fraction within 1e−10. Report failures before interpretation. This is exploratory reanalysis of the same histories. No claim of causality or controller change.

## Results

**Walking time passed. Extra cancellation during walking failed.** The fly spent much less of a missed reversal under a walk command. The gap was positive in all 12 histories with both outcomes (+46.94 percentage points left and +45.33 right across turns).

| Median | Correct | Miss | Eligible correct / missed |
|---|---:|---:|---:|
| Time commanded to walk | 80.00% | 34.85% | 115 / 20 |
| Gross impulse during walking as share of total | 73.50% | 29.47% | 115 / 20 |
| Cancellation during walking | 84.20% | 83.13% | 112 / 17 |
| Cancellation during stop commands | 99.67% | 99.84% | 69 / 17 |

The duration and impulse filter excluded 6 walking and 49 stopped portions. Walking cancellation was lower on left misses by 2.45 points and higher on right misses by 1.34 points. Only 4/11 histories showed an excess. Recombination error was at most 4.45e−16.

Only five misses in four histories matched (three left, two right, no reuse). All five showed less cancellation than their controls, median difference −1.51 points. **Matching is inconclusive** given the limited overlap. The A100 gap is consistent with spending longer stopped, when nearly all ground moments cancel. Forcing more walking could disrupt appropriate pauses or balance.

[Gaps](phase2-a101-gaps.csv) · [Histories](phase2-a101-histories.csv) · [All pairing attempts](phase2-a101-pairs.csv) · [Matching](phase2-a101-matching.csv) · [Run walking_exposure.py on A100 turns](../experiments/06_autonomy/walking_exposure.py) · [A102](phase2-a102.md)
