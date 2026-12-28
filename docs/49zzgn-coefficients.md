# 49zzgn · Reader coefficients versus spike changes

## Plan before analysis

Use 49zzgj, 49zzgk and 49zzgm. Reconstruct the frozen 32-term reader and verify every score and choice. Keep the two right MBON07 cells fixed by the prior plans. At unchanged recorded counts compare the original coefficients, assigning both their arithmetic mean, and swapping their coefficients. Keep all other terms unchanged. Recompute choices, late triples, acquisition and episode-two choices. Report agreement with original choices by run. A diagnostic is interpretable for this comparison only if it preserves ≥95% of baseline choices and ≥15/16 baseline triples. If equalizing reduces the observed six-triple difference by at least half while meeting this gate, call it sensitive to weighting. If a gap of ≥4 persists call it persistent at fixed spikes. Otherwise report an intermediate or inconclusive result.

At each freeze's first divergent decision per history, verify preceding choices and stimulus labels and quantify the candidate's spike difference change oriented toward the original choice before and after applying its calibrated coefficient. Use archive order for same-episode ties after checking scores. Report whether substituting the original candidate term alone restores that decision, including each of the two omission errors. No extrapolation to rerun dynamics. This diagnostic is retrospective. A large persistent difference with weak matched evidence needs independent comparison before claims of specificity.

## Results · a four-triple gap remained with equal coefficients

| Coefficients | Baseline agreement | Baseline triples | First freeze | Second freeze | Difference |
|---|---:|---:|---:|---:|---:|
| Original | 156/156 | 16 | 8 | 14 | 6 |
| Equal | 156/156 | 16 | 10 | 14 | 4 |
| Exchanged | 155/156 | 16 | 11 | 13 | 2 |

Both diagnostics passed the baseline agreement gate. Equalization left four triples of separation, passing the persistence criterion. Exchanging the weights narrowed the gap further. The reader contributes to the observed effect. Neither manipulation predicts subsequent behavior under changed decisions because the spikes and histories are fixed.

Before each first divergent choice, recorded choices, contacts and stimulus labels agreed. The change in candidate spike difference toward the original option ranged from +6 to +20 for the first freeze. For the second freeze the two changes were +17 and +11. With the negative reader coefficients these reduced the original option's advantage. Replacing the candidate term alone restored all seven first changes for the first freeze and both for the second. The latter margins moved from −0.002223 and −0.000325 to +0.057579 and +0.038370.

The two matched controls support a role for plasticity at both cells under the engineered protocol. An independent comparison should include a joint freeze to test whether either can compensate for the other. Avoid inferring native dopamine signaling from these effects.

Run 49zzgn_coefficients.py. [Score controls](49zzgn-summary.csv) · [First changes](49zzgn-first.csv)
