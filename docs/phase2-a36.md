# A36 · Can the sensory circuit release the stopped state?

## Plan before simulation

Keep the A32 network, matched pulses and zero input after 4 s. Apply the existing continuously decaying spike-frequency adaptation only to the olfactory, ALPN and ALLN classes from experiment 38, leaving downstream motor cells unchanged. Use 1 s decay and 0.25 and 0.5 mV increments as in A34. The longer decay relative to experiment 38 tests the period after odour ends. Require the exact 3,396-cell population and no changes to wiring. Use both A32 seeds and the verified A34 zero control. Report firing in the four named A35 excitatory source types, CB0543, DNge054, DNbe003, DNg100 and bilateral DNa02.

Require ≥12 pre-odour walking windows, all last ten pre-offset windows stopped, spontaneous restart by one second, ≥16 walking windows in final air and correct signs for both strong cues on both seeds. Report any partial pass. Prefer the smaller passing gain, freeze before any fresh trials. No phase switch, artificial kick, lesion, past spike substitution or manual motor command.

## Pre-run correction

Both initial workers stopped at population validation before simulation. The earlier summary gives 3,396 annotated cells. Experiment 38 code filters to roots present in the model. Only 3,395 are present (2,281 olfactory, 685 ALPN, 429 ALLN). Require those 3,395 unique model targets and 3,396 annotated roots. No outcome threshold changes.

## Results

The lower 0.25 mV gain passed both histories. Both had 19/20 pre-odour walking windows and zero in the last ten windows before offset. They restarted in windows 6 and 11 (300 and 550 ms). Final walking was 18/20 and 20/20. Final DNge054 was silent, DNbe003 reached 34 and 36 spikes and DNg100 reached 88 and 105. The monitored VA6_adPN, lLN2T_c and M_l2PNm16 sources were silent at the end. Both strong steering signs were correct. At 0.5 mV the second history failed both stopping and final walking. Freeze 0.25 mV, 1 s decay on the 3,395 sensory cells. This is a model change chosen in development. It preserves connectivity and runs continuously. The original model remains the default.

[All runs](phase2-a36-summary.csv)
