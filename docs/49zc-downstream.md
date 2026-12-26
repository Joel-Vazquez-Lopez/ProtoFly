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

## Fresh results · 26 December 2026

**Four direct targets replicated. No descending nominee passed.** The 120 simulations matched through the prefix checks, including candidate and motor bins. Rewarded target MBON spikes decreased by 51.56% and 51.39% under DM1 and DM4 reward respectively, with 20/20 decreases each. Unrewarded spikes increased by 0.041% and 0% respectively. Both assignments passed.

Values are matched minus opposite spike counts. L and R refer to the source. Hits count seed averages in the predicted direction. Onsets give the start of the first qualifying 50 ms window in simulation time, with the update at 300 ms. A dash means no window qualified. The [full table](49zc-test.csv) includes both baseline comparisons and uses −1 for absent onset.

| Anatomical target | DM1 L | DM1 R | DM4 L | DM4 R | Hits | Onset ms | Result |
|---|---:|---:|---:|---:|---:|---:|---|
| AL-MBDL1 left | +21.1 | +31.0 | +21.8 | +28.9 | 10 | 300 | pass |
| CRE050 right | +16.7 | +13.1 | +15.3 | +11.6 | 10 | 300 | pass |
| LHPV7c1 right | +9.9 | +9.0 | +10.7 | +9.9 | 10 | 300 | pass |
| PPL107 right | −19.1 | −7.8 | −19.1 | −11.1 | 10 | 350 | pass |
| DNp68 left | −3.3 | −1.6 | −3.9 | −2.6 | 10 | — | fail |
| DNa10 left | −5.1 | 0.0 | −3.8 | −3.6 | 8 | 350 | fail |
| DNg104 left | −6.1 | −1.6 | −4.1 | −3.5 | 10 | 450 | fail |

Every descending nominee missed the two-spike minimum on right-source DM1. DNa10 also missed the seed test. This screen can miss distributed or side-specific effects. The locked shortest paths were MBON09 → AL-MBDL1 and LHPV7c1, MBON24 → CRE050, MBON04 → PPL107, MBON05 → MBON33 → DNp68, MBON05 → AOTU063a → DNa10 and MBON21 → CRE100 → DNg104. Only the first connection is tested by [49ze](49ze-edge.md).
