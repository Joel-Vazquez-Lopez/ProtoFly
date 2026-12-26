# 49zc · Where does the memory signal travel?

## Plan before analysis and simulation

Freeze the [49z](49z-context.md) detector and training records. Retain the four disabled DNge054 → DNg100 connections, 50 Hz BPN input, hand-set ×5 KC weights, 200 ms observation, 80% conditional depression, direct reward bit, and 100/20 Hz identity plus 50/10 Hz common sensory rates. No fitting to motor outcomes. Hold odour, source side and random draws constant when comparing the matched reward assignment with the opposite one. Positive means more spikes after matching reward. Use counts over 100–1000 ms, including the identical prefix.

### Discovery and locked candidates

Use only the six full-strength test seeds 49907–12 for discovery. Find directed nonzero paths from the 17 eligible MBONs using the actual transmitter mapping and lesion. Exclude all MBONs, KCs and sensory cells from candidate endpoints. Consider annotated cells within one to three edges. Require a consistent sign of the mean difference for each of the four odour × source-side combinations and a signed mean ≥2 spikes per combination. Require the average of all four differences to have the predicted sign for ≥5/6 seeds. Rank by the smallest signed mean across combinations, breaking ties by shorter distance then root ID. Lock the top four non-descending cells and top four descending cells (annotation super_class descending). Do not fill vacant slots with weaker cells. Report discovery counts by distance and class, the strongest near miss if no descending cells qualify, and a shortest path for each nominee, maximising minimum absolute synapse count on ties. Compare frozen directions descriptively at half intensity on 490101–6. This is a screen for a common reward effect, not a directional turn test.

### Independent test

Before reading new outcomes, save the IDs and signs. Run fresh full-strength seeds 490201–10 with both odours and both source sides under baseline, DM1 reward and DM4 reward. Verify all 200 ms KC prefixes and the four initial motor windows against baseline. Verify the 49z MBON gate (≥30% rewarded decrease, <10% absolute unrewarded change, lower rewarded spikes in ≥17/20 trials in both assignments). Stop interpretation if it fails.

Per candidate require ≥2 signed mean spikes in **each** of the four combinations, and a one-sided exact sign tail ≤0.05/8 on the 10 seed averages, ties counted against prediction. This requires 10/10 positive signed seed averages. Require a signed matched-minus-baseline mean ≥1 spike for each odour and an absolute opposite-minus-baseline mean <1 spike per odour. These diagnostic thresholds are hand-set. Report all candidates regardless of success, separate sides and odours, first post-update 50 ms bin with ≥0.5 signed mean spike change averaged across all conditions (descriptive), and distances. Never treat a path or a co-response as causal mediation.

### Decision

A replicated signal outside the MBON population supports a downstream readout. A replicated descending signal motivates a test of the effect of those cells on actions. If the descending gate fails, check other motor measures before intervening. Keep the two-source choice and reversal experiments gated. The simulated animal has no body feedback during these recordings.

## Discovery

The table gives eligible cells screened and the number meeting both thresholds. Sensory exclusions include sensory ascending neurons.

| Edges | Other screened | Other qualified | Descending screened | Descending qualified |
|---|---:|---:|---:|---:|
| 1 | 959 | 69 | 1 | 0 |
| 2 | 10,892 | 104 | 306 | 3 |
| 3 | 31,693 | 1 | 716 | 0 |

The [locked list](49zc-candidates.csv) contains IDs, signed routes, directions, seed counts and minimum signed means at both intensities. AL-MBDL1, CRE050 and LHPV7c1 were predicted to increase and PPL107 to decrease. The three descending nominees DNp68, DNa10 and DNg104 were all annotated left and predicted to decrease. At half intensity only AL-MBDL1 still cleared the two-spike minimum across all four combinations. DNa10 reversed in at least one combination. Anatomical side and stimulus side are separate variables.

From the repository root with the same local inputs as 49z, run these steps in order. The screen regenerates the lock, so compare against the committed file before validation.

```sh
.venv/bin/python experiments/05_learning/49zc_screen.py
git diff --exit-code docs/49zc-candidates.csv
PYTHONPATH=src .venv/bin/python experiments/05_learning/49z_trials.py baseline,local_DM1,local_DM4 --downstream
.venv/bin/python experiments/05_learning/49zc_validate.py
```
