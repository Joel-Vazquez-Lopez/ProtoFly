# 49m · Can local reward history separate the two odours?

## Plan and pass criteria, written before analysing 49l

If 49l fails, check whether baseline Kenyon cell (KC) activity supports an odour-specific memory without giving the update rule an odour label, a subtractive mask of cell identities or a list of synapses to delete. This is a feasibility test on recorded spike counts. It does not update the simulated brain or establish learning in the fly.

Use only the intact A condition of 49l (hand-set KC → MBON scale ×5). Train once on 49103–8, freeze, evaluate on 49109–14. Present one trial of each odour per training seed, alternating order across pairs. Each trial has a directly supplied reward bit. For each KC maintain a signed trace, initially zero. If the cell fired at least once, add +1 on reward and −1 on reward omission. Silence makes no update. After 12 trials, depress its existing target weights by fraction

`d = 1 − exp(−3 × max(trace / 6, 0)²)`.

These choices, including the omission signal, binary activity threshold, six rewarded trials, quadratic selectivity, gain 3 and delayed expression, are hand-set. The rule allows recovery from prior pairings. Even the maximum change leaves about 5% of the weight. No direct reward pathway or measured synaptic mechanism is assumed.

Measure the fraction of total absolute KC input removed on a held-out trial by weighting each KC's spike count by its absolute model synapse count onto the 30 target MBONs. Exclude zero-weight edges. This proxy ignores timing, feedback, inhibition from other populations and threshold nonlinearities. It is distinct from the 30% MBON spike criterion. Report both reward assignments and a control alternating the rewarded odour across seed pairs (three rewards per odour). Also compare the historical binary deletion on the exact same test trials.

**Pass per assignment** if the rewarded fraction exceeds the unrewarded fraction by at least 10 percentage points on average, wins in all six paired tests, and the absolute mean difference under alternating reward is below 5 points. These are exploratory engineering thresholds. Require both assignments for bidirectional success. Report individual pairs and numbers of changed KCs. A directional pass warrants replaying its weights in Brian2. A double failure calls for checking which input dominates the proxy before designing a new rule. No fitting to held-out outcomes.
