# A79 · Matched left and right steering pulses

## Plan before simulation

A76 found asymmetric responses on histories that differed in movement and motor drive. Isolate mechanical steering with deterministic probes. Use the same warmed-up body, 10 Hz A66 original gait, 10 ms interpolation and original contact correction. Walk straight for 1,000 or 1,050 ms from reset. Apply a constant target for 500 ms with magnitude 0.2, 0.4, 0.6 or 0.8, either sign. Keep walking. Include zero-turn controls for both start phases. No odour, pause, neural activity or guard. Measure yaw over the first 100 and 500 ms, speed and minimum up at 1 ms. Check that paired prefixes are identical. These 18 trials test the body and decoder only.

Subtract the straight control yaw for the matching onset and align each result to requested direction. Require every control and trial upright. Require 8/8 responses per side to have correct adjusted signs at 500 ms for reliable direction. Require absolute left-right difference ≤20% of the mean absolute adjusted response in ≥6/8 pairs for approximate symmetry. Call lower left response recurrent only if it occurs in ≥6/8 pairs. Report both raw and adjusted signs, including weak magnitudes. No tuning on A74–A75. This secondary probe runs only if the independent test finishes with time to verify and publish it within the session.

## Result

**Direction passed after drift correction. Symmetry failed.** All 18 probes stayed upright (minimum up 0.896). Straight commands yielded −0.147 and −0.165 rad over 500 ms. Raw yaw was correct on 6/8 left and 8/8 right probes. Both weak left pulses fell just short of overcoming right drift. After subtracting matched straight yaw, both sides reached 8/8. Only 1/8 pairs met the symmetry threshold. Left responses were larger in 8/8 pairs. At magnitude 0.8 the adjusted left and right responses were 0.988 and 0.757 rad at the first onset, 1.119 and 0.466 at the second. The weaker left response seen in mixed histories did not recur here. Two deterministic onsets do not cover the range of possible body states.

[Raw probes](phase2-a79-pulses.csv) · [Matched contrasts](phase2-a79-pairs.csv) · [Body archive](phase2-a79-body.npz)
