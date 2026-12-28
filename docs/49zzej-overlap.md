# 49zzej · Do the reliable pathways reach recruitable PAM cells?

## Plan before analysis

Intersect the 342 signed paths in 49zzeb with the 49zzei population, separating any positive-only LB3c crossing, replicated crossings on both panels, real LB3c activity and the remainder. Report source, relay, path and endpoint counts by side and predicted direction. Keep incomplete intermediate totals distinct. A preferred route requires a favorable predicted direction, matching reliable complete net relay response, positive final edge, and an endpoint with some but no reliable bilateral-panel crossing. Prioritize a passing path by largest minimum first-edge change, then largest final weight and ascending IDs. Also report any sign-consistent alternative in the recruitable set. Never infer propagation from graph overlap.

If no preferred route exists, inspect the one right PAM05 with replicated positive-only crossings but no actual LB3c spikes. Reconstruct the late signed envelope from rest and contrast against the positive-only envelope. Require loss of ≥7/8 crossings and ≥3/4 per initial reward per panel and set to implicate inhibition under fixed inputs. Rank negative sources by absolute mean contribution across panels in original bp. Test removing each frozen top-three source separately. Require ≥7/8 LB3c and ≤1/8 LB3d crossings with ≥3/4 correct per initial reward in each set for a candidate. If only nonspecific rescue occurs, deprioritize disinhibition. This replay ignores starting state and cannot demonstrate native suppression.

## Results

Only 19 of 342 paths reached any of the 11 targets with a possible LB3c crossing. All 19 ended on cells with reliable positive-only crossings under both panels. Two left and 12 right paths predicted increases, one left and four right predicted decreases. None had matching reliable net input at the intermediate. All 43 paths with matching complete relay drive ended outside the recruitable set. Neither the preferred nor alternative gate passed. The overlap groups are nested.

Right PAM05 720575940626135122 crossed on all 64 positive-only trials and none of the signed trials. The suppression gate passed in every set. Removing right LHCENT3 alone restored 32/32 LB3c and 30/32 LB3d crossings. Removing right WEDPN4 restored 0/32 and 4/32. Removing left mALB1 restored none. All failed selectivity. Generic disinhibition is a poor route to a taste-specific signal here. The next question is whether the model has sufficient signed anatomical input coverage and whether a shared missing input explains the silent population.

Run 49zzej_overlap.py. [Overlap](49zzej-overlap.csv) · [Source rankings](49zzej-edges.csv) · [Replay](49zzej-replay.npz) · [Removals](49zzej-summary.csv)
