# A47 · Can a smaller projection adjustment preserve weak steering?

## Plan before simulation

Keep the 429 ALLN neurons at 0.25 mV per spike. Reduce the 685 ALPN neurons from the A41 value of 0.25 to 0.20 mV per spike. This single engineering choice moves modestly toward the local-only condition that improved weak steering in A46 while retaining most of the projection adaptation associated with early recovery. Use the same one-second decay from rest, no other adaptation, unchanged recurrent weights and no further pulses after 4 s. Repeat the 16 matched seven-second A39/A42 sequences. Verify exact delivered streams and both target populations against A46. Record every outcome.

Apply the six A46 gates unchanged. Require 16/16 timely restarts after confirmed stops with ≥12 pre-cue walking windows, ≥6/8 histories with sustained recovery and correct strong signs in both sequences, ≥3/4 strict A39 passes in each original order, ≥8/16 paired weak slots and ≥75% total strong contrast relative to A39/A42. Report final walking and strong-cue walking separately. Passing would trigger fresh validation only. If this fails, avoid a gain sweep and trace where walking is suppressed during strong steering in the reference. No controller changes.

## Results

**Four of six criteria passed. Keep the existing reference.** All 16 runs stopped and restarted without another pulse. Fifteen restarted by one second. In the original sequence 639004 took 1.50 s. Fifteen met the final walking threshold, with 639005 in the original sequence reaching only 10/20 windows. The two failures involved different histories.

Both strong steering signs were correct in all 16 runs. Total contrast was 120.6% of the A39/A42 reference. Six of eight histories passed recovery and strong direction in both sequences, and strict original passes reached 3/4 in each order. Only 6/16 matched weak slots were correct in both directions, below the required eight and unchanged from the reference. Walking occurred in just 27/320 strong-cue windows. Steering commands alone cannot establish approach.

All nine replication checks passed, including independent reconstruction of walking and signed commands. These eight histories were reused across candidate comparisons. No independent confirmation or controller change. The next question is why walking falls away during the strong cue. No follow-up run is included here.

Run mixed.py for each seed 639001–639008 then mixed.py score in the [recovery environment](recovery.md), with the A46 archives available for target verification.

[Individual runs](phase2-a47-summary.csv) · [Decision table](phase2-a47-gates.csv)
