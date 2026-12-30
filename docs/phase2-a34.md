# A34 · Does full recurrence maintain recovered walking?

## Plan before simulation

Test both eligible nonzero A33 gains, 0.25 and 0.5 mV, on the full A32 circuit for both seeds. Use the existing adaptation equation, 1 s decay, only the four DNge054 and CB0543 cells, active continuously from rest. Keep all connections and stimuli unchanged. Verify the adapted implementation at zero gain first against both intact A32 histories. Write no new stimulus after 4 s. Require ≥12 pre-odour walking windows and the A32 stopped-state, restart and final walking criteria. Report both strong steering signs with the original clipped decoder. Prioritize the lower passing gain. No claim of natural recovery if the circuit never stops. If this fails, inspect the source of sustained upstream firing rather than escalating the gain.

## Results

Zero gain reproduced the entire original networks spike for spike. Strong left and right signs were correct across all conditions. At 0.25 mV the first seed restarted by 200 ms, the second by 2.3 s, but the final second contained only 0 and 2 walking windows. At 0.5 mV the first seed failed to stop for the required interval and the second restarted within 200 ms. Final windows were 1 and 3 of 20. Both failed. Peak recovery alone is insufficient.

[Full results](phase2-a34-summary.csv)
