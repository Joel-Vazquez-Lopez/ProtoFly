# 49zzcg · Can spikes approximate the reference decision?

## Plan before calibration

Fit one fixed linear approximation to the fractional drive difference using the 116 recorded decisions each from 49zzw, 49zzam and 49zzap policy 0. No repeated policies from a schedule. Predict first minus second reference loss from first minus second spike features, using the same actual pre-choice traces as 49zzcd only to construct training targets. Use all 30 MBON counts and the aggregate KC count per hemisphere for the 5,068 connected KCs. Derive side membership from the local annotation table and record it for reproduction. Report any omitted unknowns. No fitted intercept. Scale each difference feature by training RMS floored at one and use ridge penalty 10 on the summed squared error, fixed before scoring. No tuning. Save coefficients before scoring transfer. This is supervised by a model-derived target. Inference uses only observed spikes.

Evaluate on 49zzbw policy 1 and 49zzce policy 0 separately. Both archives informed the motivation and are retrospective. Verify original and reference scores. Ties count as errors. Require ≥17/20 early choices per odour, ≥3/4 returns and ≥6/8 late joint pairs per initial odour, at least one pair per history, no loss per odour on early decisions, and at least two more late pairs than the original spike reader in each cohort. Report per-side errors and reference agreement on episodes 2–6 and late choices. Only a pass on both qualifies for an independent live test. Otherwise retain the original policy and identify which conditions the proxy misses. No native learning claim.

## Results

The locked model used all 5,068 connected KCs (2,547 left and 2,521 right) and 30 MBON counts. No unknowns. The 348 training differences were disjoint in schedule from the two transfer sets. Original and reference scores reproduced. Neither transfer set had a proxy tie.

| Frozen cohort | Reader | Early DM1 / DM4 | Returns DM1 / DM4 | Late pairs by initial odour | Minimum per history | Reference agreement |
|---|---|---:|---:|---:|---:|---:|
| 49zzbw CB0573 | Original | 16 / 20 | 2 / 4 | 4 / 5 | 0 | 62/72 |
| 49zzbw CB0573 | Proxy | 19 / 20 | 3 / 4 | 8 / 7 | 1 | 71/72 |
| 49zzce spike | Original | 17 / 20 | 3 / 4 | 4 / 7 | 0 | 64/72 |
| 49zzce spike | Proxy | 20 / 20 | 4 / 4 | 8 / 8 | 2 | 72/72 |

**Both retrospective gates passed.** In episodes 2–6 and late choices combined, left/right DM1 accuracy out of 18 rose from 16/9 to 17/17 on 49zzbw and 18/10 to 18/18 on 49zzce. DM4 remained correct on all 36 decisions in each cohort. The proxy uses spike counts at inference but its coefficients are supervised by the reference calculation. The next step is a [fresh live test](49zzch-live.md).

[Model](49zzcg-model.csv) · [KC order](49zzcg-kcs.csv) · [Decisions](49zzcg-decisions.csv) · [Summary](49zzcg-summary.csv). Reproduce with `.venv/bin/python experiments/05_learning/49zzcg_proxy.py`. The checks refit the training coefficients without replacing the committed model.
