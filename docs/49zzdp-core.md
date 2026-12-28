# 49zzdp · Is there a larger recurrent source of approach activity?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Use the 16 unique pre-contact windows in 49zzdn and the signed graph excluding modified KC sources. In bp restrict candidate nodes to neurons with spikes in ≥7/8 histories and ≥3/4 per initial reward. Compute each node's total positive incoming count-weight product from all sources, including less reliable sources. Iteratively remove nodes with zero total or <50% supplied by other retained nodes on average. For the surviving directed positive graph, find strongly connected components. Test only components containing one or more of the four frozen leading sources. Report membership, size, and the share from within the same component for each of the four targets against the original full denominator. Test the frozen components in bs without rebuilding.

Call a shared recurrent candidate only if one nontrivial component contains all four targets and supplies ≥50% to each in both cohorts with each target active in ≥7/8 histories and ≥3/4 per initial reward in both cohorts. Verify the four original denominators against 49zzdo. Report whether the component contains directly stimulated olfactory roots if their identities are available from the local setup. Membership does not prove self-sustained activity. If passed, test persistence when ongoing odour drive stops. If failed, trace dependence on external sensory stimulation separately.

## Results

The graph criterion passed. Of 5,664 reliable positive-input candidates in bp, successive screening retained 5,548, 5,436, 5,393 and 5,391 cells. One strongly connected component of 2,262 members included all four leading sources. It supplied 99.22–99.89% of their mean positive input across both cohorts. All four met the activity gate in both cohorts.

Of the 1,497 directly stimulated olfactory roots, 303 belonged to that component. It can therefore receive substantial external drive. The screen does not imply autonomous firing, and the input shares refer to the four targets only. [Members](49zzdp-members.csv) · [Results](49zzdp-summary.csv) · [Withdrawal](49zzdq-withdrawal.md). Run `PYTHONPATH=src .venv/bin/python experiments/05_learning/49zzdp_core.py`.
