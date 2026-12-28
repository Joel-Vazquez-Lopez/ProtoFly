# 49zzdk · Is a reliable taste contrast reaching the eight active PAM cells?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Freeze the eight roots with any 49zzdh spike. Use both contact seeds for both panels and histories from 49zzdh and 49zzdj. Reconcile target counts and report new active roots separately. Compute signed incoming spike-weight sums for each active root using the 49zzbl graph excluding modified KC sources. Use the same ten 100 ms bins starting at contact and also full-contact totals. Use source spike times, not delayed arrival times. Reconcile original late sums against 49zzcu for all eight targets.

For each root, window and direction require mean signed difference favoring that direction >0, ≥7/8 strict wins and ≥3/4 per initial reward separately in all four cohort-by-seed combinations. Also require the absolute mean difference to exceed the pooled within-panel mean absolute seed change in each cohort. Report how many contrasts survive each stage. If a candidate passes, decompose its sources. Otherwise rank the largest sources of positive drive and measure how much is shared across active PAM cells before considering interventions. These are aggregate inputs, not evidence of neurotransmitter release.

## Results

None of the 176 directional input comparisons passed across the four sets. Of those, 144 missed the consistency criterion everywhere, 31 passed it once and one passed it twice. Adding the noise criterion left three passes in original bp and one in original bs. Neither reseeded set had any. The only additional active root was left PAM08 720575940625568186, one spike on reseeded bs LB3d history 3. It remains outside the frozen eight.

The [replay](49zzdk-replay.npz) is indexed by cohort (bp, bs), seed (dh, dj), panel (LB3c, LB3d), history, ascending root and bin. [Summary](49zzdk-summary.csv) uses −1 for full contact. Run `.venv/bin/python experiments/05_learning/49zzdk_active.py` with local graph and event files. [Source rankings](49zzdl-shared.md)
