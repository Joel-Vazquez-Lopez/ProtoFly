# A41 · Separate antennal receptor adaptation from central adaptation

## Plan before simulation

Keep A39 pulse schedules, wiring, thresholds, simulation times and 0.25 mV per spike with 1 s decay. Restrict adaptation to the 685 ALPN and 429 ALLN neurons, excluding the 2,281 peripheral olfactory neurons. Pooled antennal output should now match paired untreated A39 counts. Verify this window by window and report mismatch if any. Run all eight A39 seeds against their saved controls. The purpose is to test whether unadapted receptor input improves steering while central adaptation still releases the walking circuit.

Apply A39 strict criteria unchanged. Require ≥6/8 strict passes and ≥3/4 in each cue order, 8/8 timely restarts after stopping, ≥5/8 correct weak pairs and both strong signs on every history to advance over A39. Show per-seed changes and failures. Reusing seeds makes this a development test. Require independent confirmation before claiming improvement. No default changes. If this fails, retain A39 as reference and separate the cue-order and BPN pairing effects before further tuning.

## Supplemental check before full scoring

The first two A41 whole-network spike totals equalled the corresponding A39 totals. Compare pooled antenna windows and the selected recorded spike roots and ticks on all eight paired histories. Require exact array equality to call the recorded traces identical. Total counts alone are insufficient. Do not infer identity in unrecorded cells or natural receptor behaviour.

## Results

No improvement. Every selected recorded spike event and every pooled antennal count matched the adapted A39 history on all eight seeds. Pooled counts also matched the untreated controls in all 1,120 windows. Restricting adaptation to the 1,114 central neurons reproduced the A39 effect and its two failures. This establishes that additional peripheral adaptation was unnecessary for those traces under this pulse protocol. It does not show that peripheral responses would be identical at other stimulus strengths.

[Exact comparisons](phase2-a41-summary.csv)
