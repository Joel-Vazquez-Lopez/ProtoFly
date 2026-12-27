# 49zzc · Live learning with MBON spikes as the only choice input

## Plan before simulation

Keep the 49zza circuit, taste rule, sample order and layouts, 0.6 history carryover, physical controller, KC calibration, episode 5 omission and sugar switches at 8 and 9. Use paired fresh seeds 492201–212. The only score is the locked 49zzb linear combination of the 30 MBON counts for each initial sample. No comparison to an unmodified network or synaptic weights. The live controller must not compute the old drive proxy. Break ties in presentation order. The KC trace is still used to update synapses after contact. During movement receptor spikes steer the selected channel. No reward label reaches the decision code.

Run both learning histories. Also run a physical no-update arm with identical initial brain and no synaptic changes. The two schedules share the same 12 control paths because sugar is applied after termination and each next episode resets the network. Score controls against both schedules. Require exact agreement of the first episode observations, exact score reconstruction within 1e-7, ≥22/24 taste classifications correct including timeouts as errors, ≥5/6 intended contacts in episodes 2–4, both sequences reaching the intended patch on 5 and 6, both reaching the new reward by switch + 2, ≥4/5 intended contacts from switch + 2 through episode 12 and minimum upright ≥0.8. Require at least 25 percentage points more intended contacts than no update over episodes 2–4 and the late reversal interval combined. Report total and ratio choices offline on these same observations. These are diagnostics, not alternative live tests. Report all failures without changing thresholds or substituting a winning policy.

## Reproduction

Use the 49zza prepared inputs and 49zzb model. Each control block runs alternate seeds. No taste stimulus follows a control contact and its MN9 sentinel is −1. A contact in episode 5 can be counted as intended even though no sugar is delivered.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --spikes --block "$block"
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --spikes --control --block "$block"
done
.venv/bin/python "$D/49zzc_report.py"
```

The [episode table](49zzc-results.csv) labels DM1 as 0 and DM4 as 1. Layout is DM1 side (0 left), first is the first odour, sugar is the scheduled target, and delivered records actual food. [Control contacts](49zzc-control.csv), [counts in presentation order](49zzc-counts.csv) and [50 ms trajectories](49zzc-traces.csv) include both successful and failed choices.

## Results

**Failed early acquisition.** The fly reached the selected patch on all 24 learning paths and all 12 control paths. In the DM1-first schedule it chose DM4 on episodes 1, 2 and 4. In the DM4-first schedule it chose DM4 on episodes 9, 10 and 12 after sugar moved to DM1. The episode 8 switch in the first schedule was already correct before the fly had experienced the change. It cannot establish rapid learning from the switch.

| Preregistered test | Observed | Verdict |
|---|---|---|
| Initial KC and target counts, spike score replay | Identical initial observations, all scores within tolerance | Pass |
| Taste | 24/24 | Pass |
| Acquisition | 4/6, required 5 | Fail |
| Omission and return | 4/4 | Pass |
| First correct contact by switch + 2 | Episodes 8 and 11 | Pass |
| Late contacts | 4/5 | Pass |
| Minimum upright score | 0.909 | Pass |
| Acquisition plus late | 8/11 vs 5/11 without updates, +27.3 percentage points | Pass |

Overall 18/24 contacts were intended, including both omissions. Sixteen delivered sugar. The 12 shared control paths scored 13/24 when evaluated against both schedules. DM4 won 9/12 control choices. On the recorded learning observations lower total spikes would have selected the intended sample 20/24 times and the ratio 17/24. These alternatives had no control of movement or subsequent learning. See the [paired comparison](49zzd-margin.md) and [input audit](49zze-transmission.md).
