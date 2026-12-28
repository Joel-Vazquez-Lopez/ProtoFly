# 49zzfc · Does the frozen single-contact rule reject absence of taste?

## Plan before recording

Replay only the 16 withheld offset-zero omission branches of 49zzco and 49zzcs. Require exact sniff observations and choice, path and scores within 1e-7, and archived feeding, detector and stimulus readouts. Verify identical branch trace, seed, layout, first presentation and pre-contact path against the 49zzfa fork. Require zero panel drive, unchanged odour context and no replacements. Record whole-brain contact times and identities.

Apply all six unmodified 49zzfb midpoint rules. Require the previous single-contact gates and ≥7/8 strict negative margins on omissions with ≥3/4 per initial reward in each cohort. Ties are failures. Report detector counts and the existing two-spike rule separately. This control is descriptive, with no independent label permutation because only omissions are added. If a candidate passes, test whether actual spikes from a small anatomically specified input set carry sufficient single-trial information before treating it as a plausible signal. No learner edits.

## Results

All 16 omission approaches matched their archived forks and recorded contact readouts. No rule was retrained. The two-hop population, GNG projection, GNG input to LAL119 and CB0573 control each rejected 16/16 omissions. Each had also classified 32/32 individual panel contacts correctly. The direct population rejected only 5/16 omissions and output spikes from the 51 GNG recipients rejected 9/16. The established late bilateral two-spike rule had zero false alarms.

The controls address absence of stimulation in the same histories. They do not test novel stimulus types. Run 49zv_taste.py block zero with `--absence-events --fresh-events` and then `--absence-events --two-spike-events`. Score via 49zzfc_absence.py. [Replay](49zzfc-replay.npz) · [Scores](49zzfc-scores.csv) · [Small populations](49zzfd-sources.md)
