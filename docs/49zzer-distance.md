# 49zzer · How far upstream does transferable taste information appear?

## Plan before analysis

On the corrected fixed graph, compute minimum directed hop distance to any of the 307 PAM endpoints via nonzero links of either sign. Stop at distance four. Exclude both stimulated taste panels and PAM from intermediate and source groups. Keep CB0573 in the primary groups and repeat after excluding both detectors as features. This is distance to PAM, not distance from the sensory panel. Compare distance one with 49zzeq, accounting for the new exclusions.

Use full 64 intact recordings, the same ten 100 ms count features shifted once by 1.8 ms for comparability, and the same two-way transfer and sign swaps as 49zzeq. Require ≥7/8 strict wins with ≥3/4 per initial reward and positive mean in all four sets plus familywise p ≤0.05 over eight tests. Use exact integer trial Gram matrices to avoid publishing full brain recordings and reconcile direct inputs against 49zzep. Report group sizes, active roots and the number of 49zzdx reliable late sources by distance. Verify CB0573 positions and count control. If transfer appears, identify the shortest passing distance after detector removal. Compare matched source counts and identify which direct inputs sit between this population and PAM before inferring a bottleneck. If no group passes, distinguish dilution by inactive or noisy features from absent panel information.

## Results

The nearest passing group was two directed connections upstream of PAM, including after both CB0573 detectors were removed. All groups at distances two through four achieved 8/8 in every set. The one-hop comparison excluded 21 direct sources under the graph rules and retained the same 6, 7, 5 and 4 wins as 49zzeq.

| Hops | Roots | Active | Reliable late sources | Cosine | Adjusted p |
|---|---:|---:|---:|---:|---:|
| 1 | 1,726 | 233 | 0 | 0.081 | 0.4314 |
| 2 | 15,580 | 3,306 | 54 | 0.639 | 0.0302 |
| 2 without CB0573 | 15,578 | 3,304 | 52 | 0.624 | 0.0356 |
| 3 | 37,222 | 3,734 | 152 | 0.872 | 0.000031 |
| 4 | 53,042 | 405 | 13 | 0.680 | 0.0173 |

The detectors were both at distance two. The other three groups therefore repeated unchanged in the exclusion control. This localizes an association across populations of different sizes. It does not show a particular cell transferred the information. Activity means at least one arrival in the analyzed bins. Exact Gram matrices store all pairwise dot products in cohort, seed and history order.

Run 49zzer_distance.py. [Groups](49zzer-groups.csv) · [Gram matrices](49zzer-replay.npz) · [Results](49zzer-summary.csv) · [Count matching](49zzes-matched.md)
