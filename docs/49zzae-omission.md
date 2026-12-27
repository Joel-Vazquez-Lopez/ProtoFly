# 49zzae · Separate prior memory, decay and the empty contact

## Plan before intervention

In 49zzz the trace moved the one missed return (history 3, DM1) from a correct unmodified margin of +0.147 to −0.404. This motivates a post hoc, paired intervention using **all eight** 49zzw histories. Use the same episode 6 reset, seed, order and layout. The recorded normal trace and the zero-trace probe already have exact whole-brain reproduction. Add two probes per history. Hold the trace entering episode 5 unchanged for episode 6. Separately apply just the usual 0.6 decay to the trace entering episode 5 with no signed outcome update. Verify that every original episode 5 contact was empty and below threshold, and reconstruct the actual episode 6 trace exactly from the recorded episode 5 trace, centred contrast, chosen channel and negative taste. Keep all other parameters fixed. Record only the neural samples. No walking or new taste.

Compare hold against zero for prior memory, decay against hold for decay, and the original against decay for the signed outcome update. Reconcile this ordered difference with the measured net effect to 1e-7. Call the update sufficient to reverse the missed choice at that state only if both hold and decay select DM1 and the original selects DM4. If hold alone selects DM1, distinguish a decay-driven reversal. Report target and alternative changes in both right MBON07 cells and the right MBON02. Call a broadly adverse update only if ≥6/8 target margins decrease relative to decay, including ≥3/4 per initial reward, and original choices are worse by ≥2 net contacts in this choice-only comparison. Never give the live fly an omission flag. The comparison cannot justify ignoring all negative feedback, which also signals genuine reversals.

## Reproduction

After [49zzz](49zzz-reset.md), reconstruct the two additional neural conditions using the original 49zzw archives.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --omission-probe
done
.venv/bin/python "$D/49zzae_omission.py"
```

## Results

All eight empty-patch observations were below the taste threshold and reconstructed the next trace exactly. The record index check was corrected before the probes ran. The four conditions used the same episode 6 seed, order and layout within history. Only the original condition had a physical run.

| Condition | Correct choices | History 3 target margin | History 5 target margin |
|---|---:|---:|---:|
| Clear memory | 6/8 | +0.147 | +0.243 |
| Hold earlier memory | 7/8 | +0.395 | −0.064 |
| Decay only | 7/8 | −0.196 | +0.049 |
| Decay and negative update | 7/8 | −0.404 | +0.181 |

**Decay alone reversed history 3.** It also rescued history 5. The negative update further reduced the history 3 margin by 0.208. It reduced margins on six returns (3/4 per initial reward) but changed zero choices relative to decay alone. The criterion for a broadly adverse update failed. Neither dropping negative feedback nor holding memory fixed showed a net decision gain here. These are ordered interventions in a nonlinear circuit. A different ordering could give different effects.

| Right MBON | Mean target / alternative spike change from update | History 3 target / alternative |
|---|---:|---:|
| MBON07 …363 | +5 / +0.75 | +10 / +9 |
| MBON07 …956 | +3.75 / +0.125 | +8 / +7 |
| MBON02 …340 | +2.75 / +1.25 | +5 / +2 |

[All four margins and ordered effects](49zzae-returns.csv) · [MBON counts](49zzae-counts.npz). The array uses history, condition in table order, target then alternative, and cell in [reader order](49zzg-cells.csv). The three differences sum to the [measured net shift](49zzz-returns.csv) for every history.

Keep the live update unchanged. The next comparison should test whether the same decay sensitivity recurs under independent neural draws with each stored history fixed. Evaluate genuine reward changes alongside omissions before using any modified retention rule.
