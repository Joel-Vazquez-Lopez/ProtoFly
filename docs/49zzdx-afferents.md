# 49zzdx · Does any direct PAM input reliably favor LB3c?

## Plan before analysis

Use the original and contact-reseeded recordings from 49zzdh and 49zzdj. Screen every nonzero signed edge into all 307 recorded PAM cells in the late 100–1000 ms window. Use the 49zzbl graph excluding modified KC sources. Include sources without a CB0573 path. Identify stimulated and PAM sources separately. Reconcile all source counts on original recordings against the full archives and the eight active targets' net inputs across all four sets against 49zzdk. No graph changes.

A source must change by ≥1 spike on average in the same direction with ≥7/8 strict wins and ≥3/4 per initial reward in each cohort and each contact seed. Require absolute mean difference greater than mean within-panel absolute change across seeds per cohort for each sign-consistent candidate. Identify edges favoring sugar by increased excitation or reduced inhibition, and report the reverse separately. Count distinct targets by side. Score target net signed drive using the corresponding direction and identical consistency and noise rules but with a strictly positive signed mean rather than one spike. Report reliable sources even if net input fails.

If an edge favors sugar reproducibly, trace the largest by minimum signed gain across sets, breaking ties by ascending source then target ID. If none pass, map the nearest upstream reliable signals one hop before the PAM inputs. This is a retrospective screen and does not establish reward delivery.

## Results on the restricted graph

No source passed in either direction among 1,725 direct sources and 4,079 edges reaching 297 PAM cells. No endpoint passed the net input criterion. **Correction** — the original source exclusion removed fixed MBON outputs. Use [49zzeb](49zzeb-fixed.md) for the corrected screen and all subsequent interpretation.

Run 49zzdx_afferents.py. [Nodes](49zzdx-nodes.csv) · [Edges](49zzdx-edges.csv) · [Replay](49zzdx-replay.npz) · [Hits](49zzdx-hits.csv) · [Targets](49zzdx-targets.csv)
