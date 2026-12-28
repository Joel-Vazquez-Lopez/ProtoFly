# 49zzet · Does taste contrast survive the projection onto direct PAM sources?

## Plan before analysis

Use 49zzer groups one and two. Exclude both CB0573 detectors from distance two. Remove learned MBON targets from the readout mask for distance one, so incoming weights are complete there. Keep all other fixed afferents including recurrent and sensory sources when forming totals. Reconcile all signed late emission totals against 49zzeb where available. Use the same delayed 100 ms bins as 49zzer for input arrivals. Output features are the direct cells' own emissions shifted by 1.8 ms to represent arrival at PAM. This is a population comparison, not a simultaneous membrane reconstruction.

Form weighted count differences at each eligible direct cell for distance-two excitation, distance-two inhibition, their signed sum, all fixed positive inputs, all fixed negative inputs, total signed inputs, and output spikes. For each stage test the full eligible direct population, the active subset and the remaining silent subset. Keep counts unnormalized. Require all four directional gates and one-sided familywise p ≤0.05 over 21 tests with the paired 49zzer sign swaps. Record zero-vector cases as failures. Preserve the integer Gram matrices. If the total input transfers despite failed output, prioritize native state and spike conversion. If distance-two drive transfers but total fails, quantify dilution from other arrivals. If only separated signs transfer, examine cancellation. If distance-two projection already fails, isolate concentration by synaptic weight and anatomical convergence. Report the single active sign-matched relay separately without inferring downstream reward.

## Results

None of the 21 comparisons passed. Excluding 22 targets with learned inputs left 1,704 complete direct recipients, 222 active and 1,482 silent. The distance-two signed projection achieved 7, 6, 6 and 7 wins over eight comparisons in each set. The full signed projection fell to 4, 7, 6 and 5. Output spikes scored 6, 7, 5 and 4. Separating positive and negative inputs did not restore transfer. The smallest adjusted p was 0.103 for distance-two negative inputs at silent targets.

The aligned active case from 49zzes was right SAD084. CB0543 provided increased inhibition and SAD040 and DNg34 provided less excitation. Its net input decreased consistently, but the spike change did not replicate. The final edge to left PAM07 is positive. These observations prioritize the projection operation rather than a new gain on this relay.

Run 49zzet_projection.py. [Replay](49zzet-replay.npz) · [Results](49zzet-summary.csv) · [Weight controls](49zzeu-weight.md)
