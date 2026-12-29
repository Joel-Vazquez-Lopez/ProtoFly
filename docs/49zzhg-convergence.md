# 49zzhg · Can CB0631 recruit additional excitation at the 17 PAM partners?

## Plan before analysis

Enumerate every positive fixed direct path or positive two-edge path from left CB0631 to the 17 right MBON07 PAM partners. Keep non-PAM internal cells distinct from endpoints, exclude all 307 PAM cells as relays, exclude self loops and avoid any plastic inputs. Verify the first edge against 49zzhb or 49zzhc and the last edge against 49zzha. Check for additional positive plastic paths explicitly. For each intermediate compute an optimistic contribution of the frozen 49zzhf CB0631 train in isolation and on top of its signed archived drive from rest, before resets. Compare with the unmodified drive to identify newly recruited crossings. For each PAM compute the sum of refractory upper bounds of all available terminal edges plus direct CB0631. Report the full structural bound and the bound using only relays with crossings in the signed replay. These are route-specific limits, excluding unrelated background and longer paths.

Require a structurally possible >7 mV and the same bound after limiting relays to those crossing on each trial in ≥7/8 LB3c contacts with ≥3/4 per initial reward in all groups to advance a route. Report controls separately. A crossing bound does not establish a spike. If there are no indirect paths, stop at the direct bound and report that outcome. No changes to the network.

## Results · the routes end at different cells

Only one positive path via a non-PAM intermediate reached the 17 partners. Left CB0631 projects to right SMP503 (weight 10), then to right PAM11 root 720575940639358579 (weight 6). The direct edge goes to left PAM11 root 720575940616882757. No plastic path was omitted.

SMP503 peaked at 1.177 mV from the simulated CB0631 train in isolation. Its combined maximum with signed background was 0.633 mV with zero new crossings. Even ideal refractory-limited trains would contribute at most 3.983 mV through the right terminal and 3.319 mV through the left. Neither target can sum the two contributions. None of the 17 route-specific bounds passed on reward or control. Other sources, pre-contact state, recurrent dynamics and longer paths remain open.

Run experiments/05_learning/49zzhg_convergence.py. [Contacts](49zzhg-contacts.csv) · [All partners](49zzhg-summary.csv) · [Replay](49zzhg-replay.npz)
