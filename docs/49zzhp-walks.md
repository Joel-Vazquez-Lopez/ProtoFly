# 49zzhp · Can the fixed trio teach after an independent first walk?

## Plan before schedule generation

Use 16 empty-memory histories and 32 fresh seeds starting at 520101. Balance layout and sampling order twice per initial reward and episode using stream 520000. Check published seed columns and commit the schedule before simulation. Keep the 12-target 49zzgj protocol, scaled KC weights, calibrated choice reader, full panels, episode resets and existing trace rule. Only the feedback sign changes. Count left and right CB0573 and right CB0542 events whose first effect lands inside the first contact second. Use original weights 5, 7 and 6 with strict sum >60. Record the original bilateral and CB0542-only outcomes as diagnostics. No direct reward label in the update. Verify source identities, event counts, scores, trace and both paths.

Walk twice in each history. At the second seed also score two matched sniff-only controls, zero memory and sign-reversed memory. Use the same layout, sampling order and 12 targets. Require all chosen sources reached, minimum upright ≥0.8, perfect taste detection on contacts, both outcomes represented at first contact, ≥14/16 correct second choices with ≥7/8 per initial reward, at least four more than zero memory and four more than sign reversal. Report exact paired sign-swap p against each control with Holm correction, requiring both adjusted p ≤0.05 for statistical support separately from behavioral gates. Report ties, latency, reward versus no reward and layout changes. No seed replacement. Two low-priority workers on separate histories. This is a programmed feedback test and does not demonstrate PAM learning.

## Results · passed both behavioral and statistical criteria

All 32 walks reached the chosen source. Minimum upright was 0.9090. On 29 rewarded and three unrewarded contacts the frozen rule, right CB0542 alone and the original bilateral rule all classified taste correctly. Median trio latency on rewarded contacts was 119.1 ms. The two alternatives were logged only. No causal advantage over those gates can be inferred.

| Second decision | DM1 | DM4 | After reward | After no reward | Layout changed | Total |
|---|---:|---:|---:|---:|---:|---:|
| Learned and walked | 8 | 8 | 13 | 3 | 6 | 16/16 |
| Memory cleared | 2 | 5 | 6 | 1 | 3 | 7/16 |
| Sign reversed | 0 | 0 | 0 | 0 | 0 | 0/16 |

There were no ties. Learned choices won nine and lost zero against cleared memory (paired p and Holm p = 0.00390625). Against reversed memory they won 16 and lost zero (paired p = 0.00003052, Holm p = 0.00006104). The controls were additional sniff decisions at the same seed. Only the learned choice was walked. Thirteen first choices happened to be correct. [49zzhq](49zzhq-opposite.md) pairs every first approach with the opposite real stimulus to address this imbalance.

The program counts upstream spikes, applies a signed memory update and uses a calibrated reader. The body and brain reset between walks. This tests immediate acquisition for two odours. Longer retention and native reinforcement remain open.

Run experiments/05_learning/49zzhp_walks.py for blocks 0 and 1 in the body environment, then 49zzhp_score.py. [Schedule](49zzhp-schedule.csv) · [Walks](49zzhp-walks.csv) · [Choices](49zzhp-choices.csv) · [Tests](49zzhp-gates.csv) · [Replay](49zzhp-replay.npz)
