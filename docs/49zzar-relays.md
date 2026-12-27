# 49zzar · What reaches the nine weak taste relays?

## Plan before analysis

Use the paired final 900 ms counts from 49zzah. Take the distinct second relays on the 49zzai paths first failing at step two. For each, include once each incoming edge from a passing first relay on those paths. Separate the bilateral CB0573 contribution within that set. Compute signed contact count times presynaptic spike count for this set, remaining inputs and net input, sugar minus empty. Exclude the four disabled links. Confirm selected cells have no modified incoming KC weights. Reconcile all contributions exactly. Report both hemispheres and the absolute incoming magnitude share of the selected inputs on sugar.

A consistent input has positive mean and positive shifts in ≥7/8 pairs with ≥3/4 per initial reward. Flag cancellation when consistent selected input loses at least half its mean to opposing remaining input. Count relays with consistent net input and zero spikes in both conditions. If ≥5/9 show this pattern, prioritize membrane recording under the same drive, otherwise prioritize the failing input stages. Report individual results regardless of this threshold. Selected on measured output, these contact products do not include spike timing, threshold or causal attribution. No stimulation or model changes.

## Results

All nine relays received consistent selected input. Seven had consistent net input and six of those were silent, meeting the five-cell criterion for voltage recording. Three of the six were left (CB0032, CB0114, CB0631) and three right (CB0272, CB0114, CB0032). The active left CB0546 had a positive net change. The silent right CB0546 and left SLP234 had mean changes of the opposite sign after other inputs were included.

Only left CB0631 received a CB0573 contribution within these selected paths. Its mean paired difference in contact-weighted spikes was +543.875 from CB0573, +2090.625 from all selected inputs including CB0573 and +1720.5 net. This does not isolate a causal connection. The [membrane test](49zzas-voltage.md) uses the same matched physical states.

[All nine relays](49zzar-summary.csv) · [Paired inputs and output](49zzar-pairs.csv). Run `.venv/bin/python experiments/05_learning/49zzar_relays.py` after 49zzah using the local 49j graph.
