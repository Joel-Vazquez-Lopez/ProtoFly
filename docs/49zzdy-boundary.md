# 49zzdy · Which reliable inputs reach the immediate predecessors of PAM?

## Plan before analysis

Apply the 49zzdx four-set count and noise criterion once across all roots. Exclude PAM and stimulated panel roots as starting or intermediate cells. Enumerate signed two-edge paths from reliable sources through non-PAM predecessors to the 307 PAM endpoints. Use the same fixed graph exclusions as 49zzdx. Verify that no qualifying direct source was missed and reproduce the archived input counts. Compute the net signed drive of every eligible intermediate across all windows, with the 49zzdx net criterion. Separate predicted increases and decreases in PAM input. Count intermediate silence, sign-consistent net input, target side, and distinct endpoints.

For paths predicting increased PAM drive, prioritize a positive final edge, increased upstream excitation and an intermediate with a reproducible net gain. Rank by minimum gain on the first edge across four sets, then final edge magnitude, source, relay and endpoint IDs ascending for remaining ties. If no such joint candidate exists, rank the same positive paths without the net criterion to localize where contrast is lost. For the selected relay, inspect competing drive and compare the strongest new sensory input against absolute recruitment. Do not equate signed paths with demonstrated spike propagation.

## Results on the restricted graph

Of 247 eligible responsive sources, 52 reached a candidate relay among 1,704 eligible intermediates. The 329 signed paths predicted 187 increases and 142 decreases. Nineteen met the positive priority rule. All 12 joint passes ran through silent left CB0546, root 720575940627113544, to six left endpoints (four PAM01, one PAM06, one PAM15). The strongest first edge came from right CB0542, root 720575940634900855, weight 7 and minimum gain 267.750. Left CB0542, root 720575940628972048, had weight 11 and minimum gain 199.375.

The restricted graph omitted fixed MBON outputs. [49zzeb](49zzeb-fixed.md) supersedes these path counts and preserves the same relay choice. Run 49zzdy_boundary.py. [Paths](49zzdy-paths.csv) · [Nodes](49zzdy-nodes.csv) · [First edges](49zzdy-first.csv) · [Last edges](49zzdy-last.csv) · [Replay](49zzdy-replay.npz)
