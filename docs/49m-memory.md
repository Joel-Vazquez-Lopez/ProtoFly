# 49m · Can local reward history separate the two odours?

## Plan and pass criteria, written before analysing 49l

If 49l fails, check whether baseline Kenyon cell (KC) activity supports an odour-specific memory without giving the update rule an odour label, a subtractive mask of cell identities or a list of synapses to delete. This is a feasibility test on recorded spike counts. It does not update the simulated brain or establish learning in the fly.

Use only the intact A condition of 49l (hand-set KC → MBON scale ×5). Train once on 49103–8, freeze, evaluate on 49109–14. Present one trial of each odour per training seed, alternating order across pairs. Each trial has a directly supplied reward bit. For each KC maintain a signed trace, initially zero. If the cell fired at least once, add +1 on reward and −1 on reward omission. Silence makes no update. After 12 trials, depress its existing target weights by fraction

`d = 1 − exp(−3 × max(trace / 6, 0)²)`.

These choices, including the omission signal, binary activity threshold, six rewarded trials, quadratic selectivity, gain 3 and delayed expression, are hand-set. The rule allows recovery from prior pairings. Even the maximum change leaves about 5% of the weight. No direct reward pathway or measured synaptic mechanism is assumed.

Measure the fraction of total absolute KC input removed on a held-out trial by weighting each KC's spike count by its absolute model synapse count onto the 30 target MBONs. Exclude zero-weight edges. This proxy ignores timing, feedback, inhibition from other populations and threshold nonlinearities. It is distinct from the 30% MBON spike criterion. Report both reward assignments and a control alternating the rewarded odour across seed pairs (three rewards per odour). Also compare the historical binary deletion on the exact same test trials.

**Pass per assignment** if the rewarded fraction exceeds the unrewarded fraction by at least 10 percentage points on average, wins in all six paired tests, and the absolute mean difference under alternating reward is below 5 points. These are exploratory engineering thresholds. Require both assignments for bidirectional success. Report individual pairs and numbers of changed KCs. A directional pass warrants replaying its weights in Brian2. A double failure calls for checking which input dominates the proxy before designing a new rule. No fitting to held-out outcomes.

## Result · 26 December 2026

**Both assignments passed the input test.** On the six held-out seed pairs the rewarded odour lost more estimated input in every pair. Mean gaps were 34.23 and 35.07 percentage points. The alternating control gap was 0.38 points. The rule changed a different set of weights depending on which odour earned reward, using only activity and reward history during updates. These fractions describe incoming spike-weight products. They do not predict the size of the change in MBON spikes.

Each pair in the second table gives DM1 / DM4 input removed, regardless of which odour received reward.

| Reward | KCs with d>0 | With nonzero target input | DM1 removed | DM4 removed | Gate |
|---|---:|---:|---:|---:|---|
| DM1 | 177 | 176 | 34.41% | 0.18% | pass |
| DM4 | 103 | 103 | 0.09% | 35.16% | pass |
| Alternating | 68 | 67 | 0.85% | 0.47% | pass |
| 49j deletion | 113 | 112 | 37.72% | 0.21% | reference |

| Seed | DM1 reward | DM4 reward | Alternating | 49j deletion |
|---|---:|---:|---:|---:|
| 49109 | 32.79% / 0.12% | 0.08% / 35.79% | 0.85% / 0.46% | 35.76% / 0.16% |
| 49110 | 34.04% / 0.21% | 0.02% / 35.20% | 0.83% / 0.49% | 37.21% / 0.29% |
| 49111 | 35.16% / 0.11% | 0.20% / 35.23% | 0.93% / 0.41% | 38.30% / 0.16% |
| 49112 | 34.81% / 0.06% | 0.01% / 35.85% | 0.78% / 0.49% | 38.37% / 0.15% |
| 49113 | 33.50% / 0.20% | 0.14% / 35.54% | 0.89% / 0.50% | 36.68% / 0.13% |
| 49114 | 36.13% / 0.37% | 0.11% / 33.36% | 0.85% / 0.44% | 40.02% / 0.39% |

Run the [analysis](../experiments/05_learning/49m_memory.py) after [49l](49l-fresh.md#reproduction-and-run-details). [49n](49n-network.md) tests these same weights in the full spiking model.
