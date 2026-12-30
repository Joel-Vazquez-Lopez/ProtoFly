# A45 · Can local activity adaptation preserve steering under reversals?

## Plan before simulation

Keep the A39 3,395-cell sensory adaptation at 0.25 mV per spike and 1 s decay. Add the same form of adaptation at 0.05 mV per spike with 1 s decay symmetrically to the 12 A16 source neurons upstream of DNa02. This small, fixed increment is an engineering hypothesis to damp persistent one-sided activity while leaving direct DNa02 readout unchanged. Require 12 distinct additional cells, no overlap, intact weights, constant parameters from rest, no new pulses after 4 s. Run all eight A39 seeds under both A39 and reversed A42 sequences. Preserve identical input schedules. No decoder or gait changes.

For original order use the strict A39 rule with matched untreated controls including contrast. For both sequences require ≥6/8 histories meeting A42 robustness (pre-walk, confirmed stop, restart by one second, final walking ≥16/20, correct strong signs under both sequences). Require ≥3/4 strict passes per original cue order. Protect recovery by requiring all 16 timely restarts after confirmed stopping. Require ≥8/16 paired weak slots correct in both directions versus A43’s six, and no loss of more than 25% of summed strong contrast versus A39 plus A42. All gates must pass to advance. Report all failures. This is a development comparison using existing histories. Require new independent validation before adoption.

## Results

Reject this candidate. All 16 runs restarted by one second, six of eight passed timing and both strong signs in both sequences, and total strong contrast reached 105% of the previous adapted total. But the original strict tally fell to 5/8 (2/4 left-first and 3/4 right-first). Correct paired weak slots fell from six to five of sixteen. A reporting lookup initially returned a pandas method instead of counts for DNge054. Explicit column indexing corrected the exported counts, with unchanged decision metrics.

[Gates](phase2-a45-gates.csv) · [All histories](phase2-a45-summary.csv)
