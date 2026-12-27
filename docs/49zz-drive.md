# 49zz · Can learned changes on existing KC outputs carry the decision?

## Plan before analysis

Use only the 49zy baseline KC recordings, side calibration and 49zw schedules. Start with the same accumulating signed eligibility and update from measured contact outcomes on each episode. Treat positive evidence as reduced excitation of the existing 30 target MBONs. Scale every outgoing KC to target edge by 1 − 0.8 × clip(10w, 0, 1) with w the corresponding signed trace component. Both scale constants are hand-set. Preserve sign, connectivity and all other edges. This is an offline feasibility screen with fixed spike counts. Do not equate aggregate drive to actual output firing.

Compare two choices. Primary is the lower total excitatory drive summed over all target edges, using raw KC counts and the modified contact weights. Secondary is the larger fractional drive loss relative to each sample's own unmodified total, an engineered normalisation requiring a reference. Report both. Ties choose the first sample. Keep the 49zw no-learning comparator. Apply all absolute 49zy physical criteria including 85% post-omission, acquisition, recovery, late and stable, minimum 80% by initial assignment, 25 points over no learning and 0.8 upright. Report the first two reversal trials and whether common drive or normalisation limits use. No retraining or fitting to the outcome. A pass would justify a live causal test with altered synapses, not prove it works in a recurrent brain.

## Results

All 15,535 mapped connections from 5,068 KCs had positive sign. [Total drive](49zz-total-summary.csv) failed. [Fractional loss](49zz-fraction-summary.csv) passed. This is a fixed-count screen only.

| Metric | Lower total | Greater fractional loss |
|---|---:|---:|
| Acquisition | 82.5% | 97.5% |
| Intended contact after omission | 65% | 95% |
| Switch episode / following episode | 15% / 31.25% | 0% / 5% |
| Recovery by switch + 2 | 75% | 95% |
| Late reversal | 80.625% | 96.875% |
| Minimum late by initial assignment | 67.5% | 96.25% |
| Stable control | 84% | 97.5% |
| Timeouts | 84 | 42 |

Both schedules used 40 physical paths, minimum upright 0.905. No learning reached 48.75% late. The result depends on comparing changed drive to a reference for the same sample. Dividing by the unmodified total removes absolute excitation differences, and each version can change its future trajectory by choosing differently. See [total episodes](49zz-total-trials.csv) and [fractional episodes](49zz-fraction-trials.csv). Run 49zz_drive.py with prepare, simulate and report after 49zy.
