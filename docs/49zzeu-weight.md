# 49zzeu · Which projection operation weakens cross-cohort transfer?

## Plan before analysis

Use the detector-excluded distance-two inputs and 1,704 complete direct targets from 49zzet. Keep source features once per connected root, repeat them once per edge without pooling, and then weight each separate edge by its native signed count. These last two Gram matrices weight each source by outdegree or by sum of squared edge weights. Compare to pooling at the target with unit signs, native signed weights, and native signed weights divided by the square root of the sum of squared incoming projection weights at each target. Include separate nonpooled-source controls after each source is rescaled to unit outgoing squared norm before pooling with its native relative weights. Verify the raw native pooled result against 49zzet. These diagnostic normalizations are analysis controls and do not alter the simulator.

Apply the same four transfer gates and familywise sign reference across all listed comparisons. Include the original unfiltered distance-two population as a benchmark, retaining all comparisons in the family. For each stage report the largest source or target shares of total paired squared differences, the top ten share, and the same for the original 52 reliable sources where identifiable. If weighting alone breaks transfer, quantify which sources dominate. If pooling breaks transfer, separate cancellation from dilution. If no operation specifically accounts for the change, report the mixed result. No causal inference or model changes.

## Results

Restricting to connected roots preserved 8/8 in all four sets. Repeating unweighted features per edge also passed, with adjusted p = 0.0254. Applying the measured weights before pooling reduced performance to 6, 7, 6 and 5 wins and adjusted p = 0.295. Pooling with unit signs also failed. Source normalization with pooling reached adjusted p = 0.0071 but passed the directional criterion in only two sets. Target normalization failed. All weights in the live model were unchanged.

The top ten sources accounted for 12.35% of unweighted repeated paired squared differences and 32.62% after weighting. The 52 responsive sources fell from 3.65% to 1.57%. Right DP1m_adPN alone contributed 8.50% after weighting. Right APL led the native pooled projection at 15.12%. The results implicate both weighting and convergence, with no unique cause established.

Run 49zzeu_weight.py. [Edges](49zzeu-edges.csv) · [Identities](49zzeu-nodes.csv) · [Largest contributors](49zzeu-leaders.csv) · [Results](49zzeu-summary.csv) · [Dilution controls](49zzev-dilution.md)
