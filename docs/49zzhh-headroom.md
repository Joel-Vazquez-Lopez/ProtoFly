# 49zzhh · Can the active sources jointly drive a direct PAM partner?

## Plan before analysis

For each of 17 partners report observed excitation-only peak from 49zzfs, the smallest remaining distance to 7 mV, and a one-second upper bound from rest using the 49zzhf kernel for each positive source with at least one effective arrival. Compute per-contact bounds using both refractory timing and the observed spike budget by summing the largest available block maxima per source up to its arrival count. Check the bound dominates actual excitation-only peaks. Report controls separately. Also report the hypothetical bound with all active sources firing at unrestricted counts subject to the 22-tick spacing. Check all wired positive sources as a structural ceiling.

Require a budget bound >7 mV in ≥7/8 LB3c contacts including ≥3/4 per initial reward across each group for timing alone to warrant follow-up. For left and right PAM11 endpoints of 49zzhg add the respective route's refractory bound to the recorded peak, excluding any duplicate contribution. Identify silent positive edges large enough individually to span the remaining gap at ideal firing rates. This is a necessary condition, never a firing prediction. No intervention.

## Results · timing alone cannot close the gap

Across 1,904 cell-contact combinations, the largest observed excitation-only peak was 0.528 mV. Even the most generous timing bound with each source's recorded count reached just 3.968 mV. No reward or control contact could exceed 7 mV under this bound. This holds for modeled synaptic input from rest over one second. It excludes prior state and external current.

Only six partners received positive arrivals. With unlimited counts subject to the refractory interval, the active sources could clear the necessary bound at only three partners. Adding the short CB0631 routes to the observed excitation peaks still gave at most 3.983 mV. Allowing every wired positive input to fire at its theoretical maximum left 15 of 17 partners above the necessary bound. One of the other two had no positive edge and one had only a single weight-six edge.

The screen found 72 silent edges from 49 distinct cells whose individual optimistic ceilings plus the stated background and route could exceed threshold. These ceilings assume ideal timing and extreme rates. They are a shortlist for checking actual input availability. None has demonstrated selective recruitment.

Run experiments/05_learning/49zzhh_headroom.py. [Partners](49zzhh-summary.csv) · [Contacts](49zzhh-contacts.csv) · [Silent candidates](49zzhh-candidates.csv)
