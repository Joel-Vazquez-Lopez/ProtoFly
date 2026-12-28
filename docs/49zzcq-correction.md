# 49zzcq · Correct only the mistaken feedback sign

## Plan before simulation

Replay the +2 move choices in histories 5 and 7 twice with the exact archived seeds, positions and odour orders. First use the actual trace. Then change only the sign of the preceding +1 feedback update. Compute the alternate trace as twice 0.6 times the earlier memory minus its actual post-update trace. Check against the negative update from observed KC activity to 1e-12. Preserve the proxy, prior history and all gains. Run through walking and contact.

Require both original choices, scores within 1e-7, sampled spikes, paths and contact counts to replicate. Check the same path audit and score reconstruction on corrected trials. A rescue requires both corrected trials to reach DM1 with strictly positive target margins, upright ≥0.8, correct stimulus and bilateral sugar detection. Otherwise report decision, motion and detection separately. This diagnostic uses known feedback labels and cannot serve as a deployable detector. If successful, check for collisions in the native contact signals without tuning on these histories.

## Results

Both original trajectories and contact counts reproduced. Changing the +1 sign alone rescued both +2 approaches. History 5 changed from −0.03312 to +0.09144, reached left DM1 in 1250 ms and produced 30 left and 18 right CB0573 spikes. History 7 changed from −0.05011 to +0.03019, reached right DM1 in 1450 ms and produced 31 left and 22 right spikes. Minimum upright exceeded 0.909. Both received the correct sugar stimulus. These are selected diagnostic cases. The intervention uses true contact labels.

Run the 49zzch recording command with block 0 only and `--correct-sign`, then `.venv/bin/python experiments/05_learning/49zzcq_correction.py`. [Trials](49zzcq-results.csv) · [Replay with paths](49zzcq-replay.npz) · [Count audit](49zzcr-counts.md)
