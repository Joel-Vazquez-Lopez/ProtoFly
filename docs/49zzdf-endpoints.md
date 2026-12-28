# 49zzdf · Do signed terminal inputs explain the five PAM endpoints?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Reconstruct the signed closure in 49zzde. Use all qualifying final edges from reachable sources, deduplicated across detectors and paths. Verify that both origins reach the same five endpoints with negative predictions only. Compute count times signed edge weight for the qualifying edges and all unmodified inputs per endpoint in every late window. Reconcile archived PAM counts and contributing source counts with the original recordings. Report identities, source response directions, total spikes, panel means and paired gains separately for both cohorts.

Require mean LB3c minus LB3d input below zero with ≥7/8 negative pairs and ≥3/4 per initial reward in each cohort to call a negative drive reproducible. Apply separately to terminal input and all inputs. Confirm whether each endpoint has enough LB3d activity for any decrease, distinguishing completely silent cells. These are aggregate weights, not voltage. If the total drive passes but the target is silent, prioritize a voltage audit. Otherwise quantify competing signals or floor effects before treating the signed path as functional.

## Results

All five endpoints were PAM08 and had zero spikes on both panels in both cohorts. A firing decrease was therefore impossible in these windows. Two CL129 sources supplied all five qualifying edges. Both fired less on LB3c, reducing positive input. Root 720575940626620568 supplied left targets and 720575940660052865 supplied right targets. Each terminal contribution passed in both cohorts. Three targets retained the decrease after all fixed inputs were included.

| PAM08 root | Side | Terminal weight | Total gain bp / bs | Negative pairs bp / bs |
|---|---|---:|---:|---:|
| 720575940604479590 | Left | 6 | −20.375 / −28.000 | 8 / 8 |
| 720575940619299054 | Left | 8 | −26.500 / −22.875 | 7 / 8 |
| 720575940619844261 | Left | 6 | −48.750 / +3.500 | 6 / 4 |
| 720575940623398524 | Right | 15 | −87.250 / −104.875 | 7 / 7 |
| 720575940627644584 | Right | 5 | −41.000 / −35.250 | 6 / 7 |

Each cohort had eight paired histories. [Inputs](49zzdf-inputs.csv) · [Summary](49zzdf-summary.csv) · [Voltage](49zzdg-pamvoltage.md). Run `.venv/bin/python experiments/05_learning/49zzdf_endpoints.py` with the original recordings and graph.
