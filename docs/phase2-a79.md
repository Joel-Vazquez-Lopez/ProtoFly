# A79 · Matched left and right steering pulses

## Plan before simulation

A76 found asymmetric responses on histories that differed in movement and motor drive. Isolate mechanical steering with deterministic probes. Use the same warmed-up body, 10 Hz A66 original gait, 10 ms interpolation and original contact correction. Walk straight for 1,000 or 1,050 ms from reset. Apply a constant target for 500 ms with magnitude 0.2, 0.4, 0.6 or 0.8, either sign. Keep walking. Include zero-turn controls for both start phases. No odour, pause, neural activity or guard. Measure yaw over the first 100 and 500 ms, speed and minimum up at 1 ms. Check that paired prefixes are identical. These 18 trials test the body and decoder only.

Subtract the straight control yaw for the matching onset and align each result to requested direction. Require every control and trial upright. Require 8/8 responses per side to have correct adjusted signs at 500 ms for reliable direction. Require absolute left-right difference ≤20% of the mean absolute adjusted response in ≥6/8 pairs for approximate symmetry. Call lower left response recurrent only if it occurs in ≥6/8 pairs. Report both raw and adjusted signs, including weak magnitudes. No tuning on A74–A75. This secondary probe runs only if the independent test finishes with time to verify and publish it within the session.
