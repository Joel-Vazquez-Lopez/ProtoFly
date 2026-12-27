# 49zzl · Live transfer of the right-side reader

## Plan before simulation

Only the right-side variant passed 49zzi. Freeze the original coefficients for all annotated right MBONs and set all others to zero at choice time. Both brain hemispheres, all 15,535 plastic connections and both steering inputs remain active. Use 49zzh at 4× modulation with the original 30-spike taste threshold. Changing the taste rule simultaneously would confound this test. Use paired seeds 492401–492412 with both original schedules and 12 new physical no-update paths using the same restricted reader.

Apply all 49zzh gates. Require identical first observations, score reconstruction within 1e-7, ≥22/24 taste classifications, ≥5/6 intended acquisition contacts, all four omission and return contacts, both recoveries by switch + 2, ≥4/5 late contacts, ≥10/11 acquisition plus late contacts and a ≥25 percentage point advantage over no updates in that window. Require minimum upright ≥0.8. Report overall and individual errors. Compare the 17-spike candidate with 30 on measured taste only. Require zero false positives and no more false negatives than 30 for a prospective safety check on classification. Without any observations from 17 through 29, call this latter comparison uninformative. Do not infer causal superiority over another cohort.

## Reproduction

The choice uses the 15 annotated right MBONs with their original coefficients, including zeros. Sensor inputs, side estimation for the signed KC update and physical steering still use both sides. The assignment never enters the spike score. All 30 counts are saved so that the bilateral comparison can be replayed.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --spikes --strong --fresh --right-only
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --spikes --control --fresh --right-only
done
.venv/bin/python "$D/49zzc_report.py" --right-only
.venv/bin/python "$D/49zzm_decisions.py"
```

[Learning records](49zzl-results.csv) · [Control paths](49zzl-control.csv) · [Counts](49zzl-counts.csv) · [Trajectories](49zzl-traces.csv)

## Results

**The return criterion failed despite 11/11 intended acquisition and late contacts.** The no-update controller reached 6/11 on the same seeds, a difference of 45.5 percentage points. Acquisition was 6/6 and late reversal 5/5. Both reached the intended patch when sugar was absent, but only one returned when it came back. Thus 3/4 fell short of the required 4/4. Both schedules reached their new reward on the switch episode. Both had already selected that odour early. [49zzo](49zzo-stay.md) tests whether the subsequent preferences depended on the move.

The first schedule missed episodes 6 and 7. The second missed 1, 8 and 10. Overall 19/24 contacts were intended, 17 delivered sugar, and the control scored 13/24. All 24 selected patches were reached. Initial observations matched, all scores replayed and the minimum upright value was 0.906. The total and ratio diagnostics would have picked 18/24 and 20/24 targets. In [49zzm](49zzm-decisions.md) the bilateral score also reached 11/11 on these recordings, so the data cannot attribute that performance to excluding left MBONs.

The original threshold was correct on 24/24 contacts. The only response between the thresholds was 18 spikes without sugar on episode 6 of the first history. The 17 threshold produced one false positive and failed. See the [uncertain taste replay](49zzn-uncertain.md).
