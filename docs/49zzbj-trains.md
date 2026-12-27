# 49zzbj · Can alignment across sources alone account for the gap?

## Plan before analysis

Use the seven verified 49zzbh relays in both conditions. Keep each positive presynaptic root's entire in-window arrival train intact, including all interspike intervals. Compute the maximum voltage contribution from each train in isolation starting at rest, including the response tail after its final event. Use the same nonnegative discrete kernel as 49zzbi. Include at least 100 ms of tail and verify the largest lag of the unit kernel lies inside that interval. Sum individual maxima plus the favorable initial-state maximum from 49zzbi. This is an upper bound for shifts of intact trains, permitting arbitrarily favorable alignment. It cannot show that such shifts are physiologically available. Verify the sum lies between the observed-timing and fully aligned bounds within 1e-6 mV. Report active input counts, strongest source and share, and counts of crossings by side and condition.

Primary test remains left CB0643 and right SMP505. Require a strict bound above threshold on ≥7/8 sugar histories with ≥3/4 per initial reward and no empty crossing before considering relative timing between sources. If no primary qualifies, prioritize input strength or within-source firing over synchrony between sources. Report all exploratory cells separately. No live circuit changes.

## Results

**No crossing was possible by shifting intact trains alone.** All 32 left and 24 right windows per condition stayed below threshold. Each bound lay between the two 49zzbi bounds. In the table, ranges count active positive sources on sugar. Shares are mean fractions of the sum of individual train peaks, excluding the initial state. The same source led each relay in all eight sugar windows.

| Relay | Side | Active | Strongest root ending | Share | Minimum gap sugar / empty (mV) |
|---|---|---:|---|---:|---:|
| CB0643 primary | L | 2–3 | LB4b …786 | 69.6% | 3.168 / 7.000 |
| SMP505 primary | R | 4–5 | ExR3 …062 | 56.4% | 1.243 / 1.209 |
| CB3199 …581 | L | 2 | …038 | 56.0% | 5.987 / 7.000 |
| CB3199 …167 | R | 1 | …857 | 100% | 6.080 / 7.000 |
| CB3199 …733 | L | 1 | …197 | 100% | 6.252 / 7.000 |
| CB3229 | L | 1 | …197 | 100% | 6.626 / 7.000 |
| CRE065 | R | 1 | …396 | 100% | 6.443 / 6.414 |

No empty contact delivered positive events to CB0643. Its strongest input is a priority for tracing. The [strength diagnostic](49zzbk-strength.md) will quantify the shortfall under actual timing. These ceilings cover only the recorded arrivals and fixed initial-state bound.

[Windows](49zzbj-windows.csv) · [Individual trains](49zzbj-sources.csv). Source −1 denotes no active positive input. Run `.venv/bin/python experiments/05_learning/49zzbj_trains.py` with the 49zzbh archives.
