# 49zt · Acquisition and reversal from the fly's own patch contacts

## Plan before analysis and simulation

Remove the assignment-specific decoder and depression policies. Use only baseline recordings. Start each simulated subject with an empty memory. On each trial present two separately sampled 900 ms KC count vectors at the initial pose. Square-root and normalise each vector. Choose the one with higher dot product against the stored signed vector. Break ties in presentation order. Hold the selected channel while walking with 49zl pose feedback, the existing side decoder, DNg100 gate and gain 0.8. No goal or reward labels enter the policy. Stop on first contact with either patch or at 2.4 s.

Only a physical contact triggers a memory update. The environment places sugar on one patch and supplies the corresponding recorded 45 odour-plus-sugar or odour-only MN9 count, cycling through its five replicates. The policy receives that count, never the sugar location. Replace memory with the selected initial feature vector after ≥30 MN9 spikes or its negative otherwise. The cutoff is hand-set between the known 45 response ranges. No update after timeout. This one-encounter rule explicitly assumes that an omission is negative evidence in a two-option task. Credit goes to the pursued sample, even after a wrong contact. MN9 is a recorded proxy here, not a proposed biological learning signal.

Use ten starting indices crossed with both initial sugar assignments. Run six trials, then covertly move sugar to the other odour for six more without clearing memory. Reset the arena and body between trials. Alternate layout each trial, offset by index. Alternate sample order every two trials, offset by index. Use 49zl fresh baseline responses on even zero-based trials and 49zq replication baseline on odd ones, advancing the index modulo ten each trial. Keep the two assignment schedules paired. Compare with a never-updating control and one that freezes memory immediately before reversal. No post-selection. These are overlapping simulation schedules, not independent animals.

Require ≥80% correct first contacts in trials 3–6 and 9–12 separately for each initial assignment, ≥8/10 schedules per assignment reaching the new rewarded odour by trial 9, ≥25 percentage point advantage over never updating in each late phase and over frozen memory in late reversal, and minimum upright ≥0.8. Count timeouts as failures. Report first trial and first reversal trial, wrong contacts, timeouts, learning curves and controls. If this passes, move from lookup tables to actual sensory reward in the live network.

## Result

**Failed.** [Trial records](49zt-trials.csv) include 20 schedules per arm. Correct first contacts out of 20 by trial were 10, 4, 4, 4, 5, 4 then 15, 4, 3, 4, 5, 4 for learning. Never-updating gave 10, 10, 10, 9, 10, 10 then 10, 9, 10, 10, 10, 9. Freezing gave 10, 4, 4, 4, 5, 4 then 15, 1, 15, 0, 15, 0. Each arm timed out six times. Wrong contacts were 168, 117 and 157 for learning, never updating and freezing respectively.

Late acquisition scored 25% and 17.5% by initial assignment. Late reversal gave 17.5% and 22.5%. Recovery by trial 9 was 7/10 and 10/10. Minimum upright was 0.905. The 720 episodes shared 107 unique command prefixes. Run 49zt_encounters.py with prepare, simulate and report in sequence, using the body environment only for simulate.
