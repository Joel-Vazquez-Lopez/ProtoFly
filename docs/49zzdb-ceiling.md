# 49zzdb · Limits of removing negative arrivals at CB0631

## Plan before analysis

Use 49zzcz timing with intact initial state. Reconstruct each late trace to 1e-6 mV. Remove the negative arrivals from the two leading LHCENT1 roots jointly, then separately test exclusion of all negative arrivals by summing only positive edge events before any binning. Finally bound prior negative state by starting at max(v,−52) and max(g,0) with positive arrivals only. Verify each step never decreases voltage. Hold positive arrivals and timing fixed. These unreset curves are valid to first threshold crossing only. Report crossing counts and first crossing time relative to contact onset, along with closest gap among noncrossers.

Require >−45 mV for ≥7/8 LB3c histories with ≥3/4 per initial reward and ≤1/8 LB3d crossings in each cohort to justify further work on that exclusion. Also report arithmetic exclusion of AN_GNG_30 together with all negative events to ask if LB3d crossings depend on it. If even the upper bound does not recruit the relay, deprioritize disinhibition. If recruitment is nonselective, look for a more specific route before intervening. No changes to the simulated graph.

## Results

No condition passed selectivity. Excluding both LHCENT1 inputs produced no crossings. The closest LB3c / LB3d gaps were 4.183 / 2.455 mV in bp and 3.769 / 4.124 mV in bs. Excluding all negative arrivals gave 8/8 crossings for **each** panel in **each** cohort. Neither removing prior negative state nor additionally excluding AN_GNG_30 separated the panels.

| Condition | bp LB3c / LB3d median first crossing (ms) | bs LB3c / LB3d |
|---|---:|---:|
| Positive arrivals | 203.15 / 193.75 | 219.60 / 188.25 |
| Positive plus optimistic state | 153.30 / 187.80 | 199.85 / 183.10 |
| Positive without AN_GNG_30 | 203.15 / 193.75 | 219.60 / 191.30 |

The first summary emitted empty-median warnings for groups with no crossings. Those values are undefined and left blank. The scorer now skips those medians. These bounds do not exhaust selective inhibitory combinations. No graph changes were made.

[Windows](49zzdb-windows.csv) · [Summary](49zzdb-summary.csv) · [Alternative paths](49zzdc-longer.md). Run `.venv/bin/python experiments/05_learning/49zzdb_ceiling.py`.
