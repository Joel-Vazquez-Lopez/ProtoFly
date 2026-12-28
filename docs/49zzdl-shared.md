# 49zzdl · Which positive inputs dominate active PAM cells?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Use the same eight 49zzdk roots and all 64 matched windows. Sum per-edge signed count products over the full second, excluding modified KC sources. Reconcile positive plus negative input with the 49zzdk archive. Freeze each target's top three positive sources by mean contribution across the original bp histories and both panels, breaking ties by ascending root ID. Evaluate fixed shares separately in each of the four cohort-by-seed sets. A dominant source must remain the largest and supply ≥50% of total positive input to that target in each set. Report zero-drive cases separately.

Count how many targets share each top-three source. For each pair compute overlap as the sum of minima of normalized positive input shares across all sources. Call common drive substantial only if a common source is in at least four frozen top-three lists and median pairwise overlap is ≥0.5 in all four sets. Report negative input magnitudes and activity of the new reseeded PAM cell separately. If a target is dominated by a single source, trace that source before considering any perturbation. If common drive fails, distinguish lateralized drive from independent inputs. This is a fixed graph comparison and cannot identify causal necessity.

## Results

Five of eight targets had a stable majority source. Right CRE011 supplied 84–86%, 79–81% and 65–67% of positive input to three right targets. Left and right SMP177 supplied 51–52% and 55–56% to one target each. The other three targets had leading shares below 50%. All had nonzero positive input. Mean negative magnitudes across sets ranged from 1.125 to 3,265.266 in signed count-product units. The new PAM08 cell fired once on reseeded bs LB3d history 3.

Right CRE011 appeared on six top-three lists, left CRE011 on five and right SMP177 on four. Nevertheless, median pair overlap was 0.244 and 0.245 in original and reseeded bp, and 0.242 and 0.242 in bs. Common drive missed the 0.50 criterion. Rankings are observations of weighted spike totals and cannot establish causal influence.

[Edges](49zzdl-edges.csv) · [Replay](49zzdl-replay.npz) · [Rankings and negative magnitudes](49zzdl-ranks.csv) · [Pairs](49zzdl-pairs.csv) · [Source activity](49zzdm-sources.md). Run `.venv/bin/python experiments/05_learning/49zzdl_shared.py`. The replay follows 49zzdk with the final two axes replaced by edge index.
