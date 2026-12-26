# 49zf · Did the left-only screen miss a bilateral descending signal?

## Exploratory plan before inspecting homologues

All three descending nominees in 49zc were left neurons and all fell short on right-source DM1. Check for the same annotated types on the right. Use all cells of each type on each side, without selecting by response. If either side is absent for a type report it as unavailable. Use the paired full-strength 49zc records. They informed the question, so this is exploratory even if thresholds pass. Compare half strength descriptively.

For each type, compute the matched-minus-opposite change in mean spikes per neuron separately by anatomical side. Test two summaries. First, average the two sides equally for a common change. Second, subtract the contralateral side from the ipsilateral side relative to the source for a directional change. Report all four stimulus means. Flag a summary only if its four means share a sign and each reaches two spikes in absolute value, with all ten seed averages strictly in that direction. This is a hand-set follow-up threshold. Do not fit weights or route the cells into the gait. A flag would require a new independent test before use.

## Results · 26 December 2026

**None of the six summaries qualified.** Each type had one cell per side. The right roots were 720575940617952034 for DNp68, 720575940627946261 for DNa10 and 720575940623503318 for DNg104. The left roots are listed in [49zc](49zc-candidates.csv).

| Type | Summary | DM1 L | DM1 R | DM4 L | DM4 R |
|---|---|---:|---:|---:|---:|
| DNp68 | Mean | −3.90 | −1.75 | −5.30 | −2.65 |
| DNa10 | Mean | −4.40 | +0.20 | −3.70 | −2.90 |
| DNg104 | Mean | −6.30 | −1.70 | −4.60 | −2.95 |
| DNp68 | Same side minus opposite side | +1.20 | −0.30 | +2.80 | −0.10 |
| DNa10 | Same side minus opposite side | −1.40 | +0.40 | −0.20 | +1.40 |
| DNg104 | Same side minus opposite side | +0.40 | −0.20 | +1.00 | +1.10 |

For DM1 from the right, the right cells changed by −1.9, +0.4 and −1.8 spikes respectively. Pooling left and right left the same weakness. At half intensity the weakest common contrast for each type instead occurred with DM4. The location of the weakness may depend on intensity or seed set. This comparison cannot separate the two.

Run `.venv/bin/python experiments/05_learning/49zf_bilateral.py` from the repository root. The [full results](49zf-test.csv) include each side, half intensity and the number of seed averages agreeing with the overall mean sign. Only the two full-strength summaries per type were eligible for a flag.
