# 49zzdj · Does changing taste exceed contact noise?

## Plan before recording

Repeat exactly the 32 49zzdh approaches, reseeding Brian only immediately before contact with seed 508101 + history in bp and 508201 + history in bs. Use the same new seed for both panels within a history. Check against existing seed columns and commit the 16-seed manifest first. Verify exact original approach, contact location and pre-contact whole-neuron spike counts for both panels within each new matched pair. Require all stimulated roots active in the late window, identical panel totals within each new pair, and at least one changed sensory event sequence against the original per history. Keep network and learned state unchanged. This perturbs all stochastic contact input, not taste alone.

For each history use the two original and two reseeded contacts. Compute L1 distance between the ten successive 100 ms population count vectors, summed over all 307 PAM roots within each bin. Compare mean distance across panels within seed against mean distance across seeds within panel. Report both and the paired difference. Require strictly positive mean difference and ≥7/8 strict wins with ≥3/4 per initial reward separately in both cohorts for panel differences to exceed noise. Score CB0573 identically as a positive control. Report single-cell-by-bin L1 distance across the PAM population separately and recheck the bilateral two-spike gate. Do not select bins. If the population gate fails while the control passes, prioritize the input to existing active PAM cells over a timing classifier. A failed gate does not prove equivalence.

## Results

All 32 new approaches verified. Within each pair, the pre-contact count vector, final pose, contacted source and total late sensory counts matched. All 12 stimulated roots fired and sensory event times changed against the original. CB0573 with two spikes per side classified all 32 fresh and all 32 original contacts correctly.

| Cohort | Group | Across panels | Across seeds | Panel distance larger |
|---|---|---:|---:|---:|
| bp | PAM population | 33.000 | 32.125 | 3/8 |
| bs | PAM population | 33.688 | 33.188 | 4/8 |
| bp | Individual PAM bins | 44.125 | 41.000 | 4/8 |
| bs | Individual PAM bins | 42.063 | 41.438 | 5/8 |
| bp | CB0573 | 54.250 | 11.875 | 8/8 |
| bs | CB0573 | 52.500 | 9.500 | 8/8 |

The detector control passed. Neither PAM distance passed. The experiment reuses histories, so the four cohort-by-seed combinations are not independent cohorts. Use the four 49zzdh commands with `--contact-noise`, then `.venv/bin/python experiments/05_learning/49zzdj_noise.py`.

[Schedule](49zzdj-schedule.csv) · [Events](49zzdj-events.csv) · [Contacts](49zzdj-contacts.csv) · [Distances](49zzdj-distances.csv) · [Summary](49zzdj-summary.csv) · [Active PAM inputs](49zzdk-active.md)
