# 49zzfm · Can right CB0499 reach PAM through active excitatory paths?

## Plan before analysis

Enumerate simple paths of one to three positive fixed edges to the 307 archived PAM targets. Exclude stimulated receptors and PAM cells as intermediates. Report paths and distinct targets by side and depth. On all 64 matched subset recordings require a spike at every stage in order, separated by strictly more than 1.8 ms per edge from the preceding spike, within one second. Use the earliest feasible spike at each stage. Score relay and endpoint recruitment separately. For each path require complete ordered chains on ≥7/8 LB3c histories with ≥3/4 per initial reward in each cohort and subset, and none on LB3d. Also require the endpoint itself to fire on zero LB3d contacts to call it selective. Report where chains stop even on failure. This screens temporal feasibility, with no causal or plasticity claim. If no selective path passes, identify the most frequent break before changing the model.

## Results · no ordered path passed

There were no direct or two-edge excitatory paths under the exclusions. Three edges gave 47 paths to 17 left targets and 99 paths to 35 right targets. Across 146 paths × 32 LB3c contacts, 4,238 sequences stopped before the first relay and 434 before the second. None reached PAM. These are repeated path counts sharing cells and histories. The control_spikes column counts LB3d contacts with endpoint firing.

Only three of nine distinct first relays fired after the source at least once. CB0038 did so in 12/32 contacts, right CB0542 in 32/32 and left CB0542 in 29/32. The two CB0542 routes converge on left CB0546, which never fired in sequence. Right CB0542 also failed to recruit an ordered left CB0631 spike. The [earlier eightfold gain test](49zzef-live.md) recruited CB0546 under full stimulation but still left its six PAM targets silent. Repeating that gain alone has little support. The next comparison should examine whether bilateral CB0573 offers an active alternative, including routes through inhibition. Longer paths, other reward targets and subthreshold effects remain open.

Run 49zzfm_routes.py with the 49zzfj contacts and corrected graph. [Nodes](49zzfm-nodes.csv) · [Edges](49zzfm-edges.csv) · [Events](49zzfm-replay.npz) · [All paths](49zzfm-paths.csv)
