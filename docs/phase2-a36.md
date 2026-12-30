# A36 · Can the sensory circuit release the stopped state?

## Plan before simulation

Keep the A32 network, matched pulses and zero input after 4 s. Apply the existing continuously decaying spike-frequency adaptation only to the olfactory, ALPN and ALLN classes from experiment 38, leaving downstream motor cells unchanged. Use 1 s decay and 0.25 and 0.5 mV increments as in A34. The longer decay relative to experiment 38 tests the period after odour ends. Require the exact 3,396-cell population and no changes to wiring. Use both A32 seeds and the verified A34 zero control. Report firing in the four named A35 excitatory source types, CB0543, DNge054, DNbe003, DNg100 and bilateral DNa02.

Require ≥12 pre-odour walking windows, all last ten pre-offset windows stopped, spontaneous restart by one second, ≥16 walking windows in final air and correct signs for both strong cues on both seeds. Report any partial pass. Prefer the smaller passing gain, freeze before any fresh trials. No phase switch, artificial kick, lesion, past spike substitution or manual motor command.

## Pre-run correction

Both initial workers stopped at population validation before simulation. The earlier summary gives 3,396 annotated cells. Experiment 38 code filters to roots present in the model. Only 3,395 are present (2,281 olfactory, 685 ALPN, 429 ALLN). Require those 3,395 unique model targets and 3,396 annotated roots. No outcome threshold changes.
