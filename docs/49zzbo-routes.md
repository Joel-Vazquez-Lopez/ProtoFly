# 49zzbo · Which taste pathways survive the panel change?

## Conditional plan before examining bilateral recordings

If 49zzbn fails the population spike criterion, compare each panel against its own empty contacts. Use the same signed graph and path rules as 49zzai, from stimulated cells to PAM in at most three positive edges (≥5 contacts each, no repeated nodes, modified KC outputs, internal stimulated or PAM cells). Require reproduction of all 719 reference paths and their first failures. Score each neuron on its paired late differences with a mean gain ≥1 spike, positive in ≥7/8 with ≥3/4 per initial reward. Count passing prefixes, first failures, silent versus active losses and reachable PAM endpoints by side. Give the input side separately. Report reliable individual PAM responses regardless of path membership. Also identify the first failure on the focal LB4b–CB0643–PAM10 routes when the source is present.

Prioritize a relay for further tracing if it reliably carries a response through the second edge to a direct PAM input, counting each relay once. If none pass, count distinct first relays passing in both panels, including CB0573 whether on the paths or not. A common response in both panels is grounds to test specificity against an alternate sensory subtype before promoting any taste readout. Two panels on the same histories are paired controls, not independent replication.

## Results

The 719 reference paths and their first failures reproduced exactly. The balanced panel reached 146 distinct PAM cells anatomically (63 left, 83 right) versus 102 (67 left, 35 right). All 20 sensory cells passed on each panel. Of those, 17 reference and 16 balanced cells appeared on selected routes. Nine reference and six balanced first relays passed along these paths. No second edge led to a reliable response on either panel. Neither panel had an individual late PAM pass.

| Origin | Left / right distinct PAM endpoints | First relay failures | Second relay failures |
|---|---:|---:|---:|
| Reference left | 67 / 35 | 160 | 559 |
| Balanced left | 58 / 24 | 227 | 15 |
| Balanced right | 24 / 81 | 388 | 21 |

Endpoint sets overlap across origins. Reference failures involved six silent first relays and eight silent and one active second relay. Both focal LB4b–CB0643–PAM10 routes failed at silent CB0643. The balanced panel replaced that LB4b root. Of 651 balanced paths, 341 failed at 11 silent first relays, 274 at seven active first relays and 36 at four silent second relays.

Three first relays passed on both panels, bilateral CB0573 and left AN_GNG_30 …049. This motivated [matched subtype testing](49zzbp-specificity.md). Path counts reuse neurons extensively.

[Paths](49zzbo-paths.csv) · [Cells](49zzbo-cells.csv). Run `.venv/bin/python experiments/05_learning/49zzbo_routes.py` with the original 49zzah and paired 49zzbn archives. Failure positions start at zero for sensory cells.
