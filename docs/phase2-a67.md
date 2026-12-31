# A67 · Load transfer before the first swing

## Plan before analysis

Use the A66 original sensor archive. Identify every restart after prior walking, before first loss. At +9 ms (before the scheduled +10 ms swing), separate the next swinging tripod from the three legs remaining in stance using walking phase. Trace each leg from −10 through +50 ms. Use A64 sustained load (three consecutive tarsal samples, upward reaction minus full commanded adhesion ≥10% weight), tarsal contact, residual vertical force, vertical up, applied steering and subsequent up minimum. Report sums of signed residual force on contacting tarsi only, in body weights. These are conservative proxies, not direct measurements of support under adhesive contact.

The pre-stated insufficient transfer flag is fewer than two confirmed remaining stance legs OR their combined residual load below 0.60 body weights at +9 ms. Compare 657014 at 1550 ms with all other restarts that stay above the 0.8 upright threshold for 100 ms. Report matched tripod separately. Require the flag at the index event and in ≤20% of other stable restarts to call it selective. Also report the count of confirmed outgoing legs, net load, left and right split, minimum up and release timing. Describe force and tilt changes without inferring causality. One known index event cannot validate a detector. Use the result to plan a controlled intervention in a separate protocol. No controller changes in A67.

## Results

The detector failed both criteria. It missed the index fall and flagged 156/169 stable restarts, including 75/88 with the same outgoing tripod. At +9 ms left hind and right middle were confirmed and carried an estimated 0.781 body weights together. Left front lacked contact. Left middle was the only confirmed outgoing leg. Left and right residual sums were 0.446 and 0.081. The matched stable medians were 0.390 and 0.525. Total residual was 0.527 versus 0.931. A negative signed estimate can occur under adhesion. Release changes the adhesion deduction itself. The jump in estimated total from 0.453 at +10 to 1.453 at +11 ms therefore cannot by itself establish an impact. An unqualified delay until two legs support weight would also intervene during most successful restarts.

[Restarts](phase2-a67-restarts.csv) · [Per-leg trace](phase2-a67-trace.csv) · [Analysis](../experiments/06_autonomy/transfer.py)
