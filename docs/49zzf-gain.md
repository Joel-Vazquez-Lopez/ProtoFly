# 49zzf · Stronger modulation at the same KC outputs

## Plan before simulation

49zze found 11/11 intended drive winners with a median margin of 0.0804, but only 17/22 agreement with the MBON reader. The alternative reader missed its 10/11 window gate with 9/11. Retain the original 49zzb coefficients. Increase the trace multiplier from 10 to 40 before clipping. This is a hand-set fourfold increase to test a larger signal, with the same 80% maximum depression, same positive trace support and unchanged negative trace handling. Do not select among gains. Apply during the entire brain and body episode. Verify the Brian2 weights.

Repeat both 49zzc schedules on exactly the same 12 seeds and reuse their zero-update trajectories, where changing the multiplier has no effect. Report all the original 49zzc gates, plus require at least two more intended contacts across the same 11 acquisition and late trials than 49zzc. Require exact first-episode sample and path agreement with the original. Report taste and contact errors separately. This is a paired development comparison. If it passes, require a fresh-seed replication before claiming generalisation. If it fails, do not tune the multiplier again on these seeds.

## Reproduction

Run after the standard and control arms in [49zzc](49zzc-live.md). The two-cohort figure and side breakdown also use the 49zzh and 49zzg files. The original multiplier of ten is inside the scaling function. The new factor of four acts on the stored trace only when applying weights. It leaves the signed update and the decay constant unchanged.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --spikes --strong
done
.venv/bin/python "$D/49zzc_report.py" --strong
.venv/bin/python "$D/49zzf_plot.py"
.venv/bin/python "$D/49zzg_sides.py"
```

[Contacts and taste](49zzf-results.csv) · [Spike counts](49zzf-counts.csv) · [Movement traces](49zzf-traces.csv) · [Shared control](49zzc-control.csv)

## Results

**Passed on the development seeds.** There were 10/11 intended contacts in the specified window, a gain of two over standard modulation and five over no updates (+45.5 percentage points). Across all 24 learning episodes there were 19 intended contacts and 17 sugar deliveries. Standard modulation reached 18 intended patches. One of its correct choices was on the first switch episode, before the new outcome could be observed.

![All contacts for both schedules with and without learning](49zzf-contacts.png)

| Test | 4× modulation | Standard | No update |
|---|---:|---:|---:|
| Acquisition | 5/6 | 4/6 | 3/6 |
| Omission and return | 4/4 | 4/4 | 2/4 |
| Late reversal | 5/5 | 4/5 | 2/5 |
| All intended contacts | 19/24 | 18/24 | 13/24 |

First-episode observations and paths matched exactly. Spike reconstruction passed. The minimum upright score including controls was 0.909. The body reached the chosen patch in every learning episode and MN9 classified 24/24 outcomes correctly. DM1-first missed episodes 1, 4 and 8. DM4-first missed 9 and 10. The new reward was first reached one and two episodes after the respective switches. The total and ratio diagnostics would have picked 19/24 and 20/24 intended samples on these recordings. They did not direct the fly.

These are two histories with the same neural seeds, repeated after development. The gain is hand-set. See [cell attribution](49zzg-sides.md) and [fresh-seed replication](49zzh-transfer.md).
