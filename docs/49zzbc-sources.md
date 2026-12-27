# 49zzbc · Which positive inputs to PAM are inactive?

## Plan before analysis

Use the original 49zzah sugar and empty recordings in the final 900 ms. Freeze the 137 targets from 49zzbb with no output in either arm and zero active positive input on sugar. Separate targets lacking any signed positive edge from those with at least one such source. For each distinct positive source, measure activity during empty and sugar contacts and signed incoming contact-weighted spike counts, excluding disabled edges. Identify sources receiving modified KC weights and exclude their input totals from direct net interpretation unless the recorded weight factors are applied. Report the full source list for left PAM08 …028 and classify both hemispheres.

For silent sources distinguish zero active positive afferents, active positive drive with nonpositive net, and active positive drive with positive net on at least 7/8 sugar contacts. Count mixed cases separately. Use a target-level gate to avoid double counting shared sources. Prioritize a mechanism only if it accounts for a strict majority of targets, requiring a strict majority of a target's eligible positive sources in that category. Report missing anatomy separately. If no majority, select the largest category for a descriptive follow-up only, naming ties. No connection or gain changes. Verify source and target spike counts against previous public aggregates.

## Results

**Opposing inputs were the majority pattern for 80/137 targets** (38 left, 42 right). Their eligible positive sources mostly received some positive contact-weighted activity but nonpositive total signed input on at least 7/8 sugar encounters. This is a count proxy, not a reconstruction of membrane voltage. The other targets comprised 26 without a positive signed edge, six dominated by no positive arrivals to their sources, three by net-positive arrivals, one by mixed histories and 21 with no majority source category.

There were 637 positive connections from 410 distinct sources. Of these sources, 240 were opposed, 107 had no positive activity on at least seven contacts, 46 had consistent positive net input, 15 were mixed and two had modified weights and were excluded from net interpretation. All 137 target outputs and all their positive source outputs on sugar were zero. PAM08 …028 had ten positive sources, including left CB0114. Six were opposed, two net positive, one mixed and one without positive drive. The ten source weights and empty-contact counts matched the 49zzba records.

[Targets](49zzbc-targets.csv) · [Sources by target](49zzbc-links.csv) · [Inputs per history](49zzbc-inputs.csv). Reproduce with `.venv/bin/python experiments/05_learning/49zzbc_sources.py` using the 49j graph, local annotation table and 49zzah recordings.
