# 49zzdi · Is early PAM firing shared before taste divergence?

## Plan before analysis

Use the paired 49zzdh recordings. Verify archived scores and compare exact spike sequences between panels for each history. In the first 100 ms count overlapping PAM events by identical root and 0.1 ms tick. Report twice the shared count divided by both counts together, treating double silence as undefined. Report median first PAM divergence, censoring at 1000 ms, and the same overlap for 100–1000 ms. Compare first divergence against the bilateral CB0573 population and report first panel-specific stimulated root spike. Verify full CB0573 late counts and sensory totals against the subtype archives.

Call early firing largely shared only if at least 7/8 pairs with ≥3/4 per initial reward have ≥80% overlap in both cohorts. Report whether PAM differs before CB0573 and how many PAM spikes precede the first CB0573 difference. These are temporal order checks, not causal proof. If sharing is brief, test whether the population difference between panels is smaller than fluctuations from independent stochastic input. If sustained, test for a late panel effect after the shared period without choosing windows post hoc.

## Results

No history reached 80% exact early overlap. All histories had at least one early PAM event. The median exact overlap in the late window was zero in both cohorts. Differences at a single 0.1 ms tick can reflect small timing shifts. They do not establish that the panel can be decoded.

| Cohort | Median early overlap | Median first sensory / CB0573 / PAM difference (ms) | PAM earlier than CB0573 | PAM events before CB0573 difference, LB3c / LB3d |
|---|---:|---|---:|---:|
| bp | 30.68% | 0.4 / 37.0 / 45.05 | 4/8 | 24 / 21 |
| bs | 23.81% | 0.7 / 33.1 / 39.4 | 3/8 | 17 / 20 |

The first PAM difference preceded the first CB0573 spike difference in seven paired histories. Thus a change in those CB0573 spikes cannot explain every first PAM divergence. The groups used identical pre-contact paths and the two panels stimulated distinct receptors.

Run `.venv/bin/python experiments/05_learning/49zzdi_onset.py` on the local 49zzdh recordings. [Sensory and detector events](49zzdi-events.csv) · [Overlap](49zzdi-overlap.csv) · [Reseeding analysis](49zzdj-noise.md)
