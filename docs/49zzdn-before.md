# 49zzdn · Do the four dominant PAM inputs already fire during approach?

## Plan before recording

Repeat the 32 original 49zzdh approaches and contacts. Record all spike events from the final 500 ms before contact, including any odour-sampling portion if walking lasts less than 500 ms. Require every walk to cover the full window for an approach-only interpretation. Check identical event streams across panel pairs before contact, including timestamps and roots, matching 49zzdh contact events, original approach controls and unchanged original PAM voltage. Compare each CRE011 and SMP177 source, each of the eight 49zzdk PAM targets and both CB0573 detectors in −500 to 0 ms versus 0 to 500 ms, using each pre-contact recording only once per history.

Require ≥1 pre-contact spike in ≥7/8 histories with ≥3/4 per initial reward separately in both cohorts for ongoing firing. Call a source strongly active before contact if it also averages at least half the LB3c first-half rate in each cohort. For contact recruitment require a mean gain of ≥1 spike per 500 ms with ≥7/8 positive and ≥3/4 per initial reward separately for each panel and cohort. No pooling. Compare with CB0573 and report total counts per target. If all leading sources are strongly active, investigate what maintains that activity before attributing it to reward. If contact recruits a source, test whether the same change occurs without taste.

## Results

All approaches verified with at least 1,250 ms of walking. Entire pre-contact event streams matched within each history across panels, and each contact reproduced the original event sequence and sampled PAM voltage. All four leading sources were strongly active before contact in both cohorts. None showed reliable recruitment by either panel.

| Cell | bp before / LB3c / LB3d | bs before / LB3c / LB3d |
|---|---:|---:|
| Right SMP177 | 538 / 537 / 543 | 530 / 530 / 523 |
| Left SMP177 | 468 / 481 / 485 | 471 / 465 / 454 |
| Right CRE011 | 582 / 582 / 577 | 598 / 566 / 567 |
| Left CRE011 | 436 / 454 / 455 | 428 / 422 / 406 |
| Left CB0573 | 0 / 129 / 0 | 0 / 123 / 0 |
| Right CB0573 | 0 / 88 / 1 | 0 / 79 / 0 |

Counts sum over eight half-second windows per column. Six of eight active PAM targets passed ongoing firing in both cohorts. None passed recruitment. Both CB0573 cells passed LB3c recruitment only. Use the four 49zzdh commands with `--before-events`, then `.venv/bin/python experiments/05_learning/49zzdn_before.py`.

[Events](49zzdn-events.csv) · [Walks](49zzdn-walks.csv) · [All cell totals](49zzdn-summary.csv) · [Upstream inputs](49zzdo-upstream.md)
