# 49zzcj · Second hidden reversal with carried memory

## Plan before scheduling

The 49zzch proxy replicated its absolute criteria in 49zzci. Stress-test that frozen reader only. Continue each of the eight 49zzci policy 1 move branches from the trace immediately after offset +3. Verify that every original late move contact reached the currently rewarded odour at +3 and audit its final trace. Do not select or drop histories. If that check fails, document and stop before interpretation. Keep gain, decay, panels, CB0573 and odour sampling unchanged. Retain the usual reset of fast neural and body state at episode boundaries. Only learned memory persists.

Use independent timing and placement streams 505000 and 505001. Within each initial reward randomly permute one, one, two and two extra stable trials across its four histories. Balance the four side/order combinations across the four histories at each prefix and each relative fork offset by permutation before truncating shorter prefixes. Use neural seeds starting at 505101, separated by 100 per history. Freeze all 44 distinct seeds before simulation. At the second fork run a reversal back to the original odour and a stay control from identical carried memory, same seeds and layouts through +3. No omission. This produces 76 physical trials. The learner sees the taste readout only after contact. Never provide the schedule to either decision or update.

Verify the initial carried traces, every update and fork, original score formula to 1e-7, exact sniff counts between fork arms at offset zero, stimulus, paths and contacts. Require minimum upright ≥0.8, ≥90% taste accuracy with all 16 fork labels correct, ≥10/12 correct additional stable trials, ≥6/8 correct last stable trials and ≥12/16 jointly correct late pairs (+2 and +3), with ≥6/8 per initial odour and ≥1 per history. Report offset zero, +1 and each arm separately. Require all gates. A pass warrants a separately planned retained-memory control to test necessity of updates. A failure warrants identifying whether retention, adaptation or feedback fails first. This cannot establish continuous neural persistence or native dopamine.

## Results

All gates passed. The first unexpected miss did not change the next choice in any history. All eight moved branches reached the new target on the following trial and retained it through +3.

| Offset from change | Moved | Unchanged | Both correct |
|---|---:|---:|---:|
| 0 | 0/8 | 8/8 | 0/8 |
| +1 | 0/8 | 8/8 | 0/8 |
| +2 | 8/8 | 8/8 | 8/8 |
| +3 | 8/8 | 8/8 | 8/8 |

Stable contacts were correct 12/12 including 8/8 last stable trials. Late pairs split 8/8 per initial reward with 2/2 per history. Taste was correct 76/76 including 16/16 at the fork. Every trajectory reached the chosen source. Minimum upright was 0.909 with zero score ties. The matched fork checks, path reconstruction, carried traces, contact stimuli and all updates passed.

These are continuations of eight histories with 44 new seeds. The 76 trials include repeated measurements. The experiment demonstrates adaptation after two misses under the engineered update and reset protocol. [49zzck](49zzck-necessity.md) separates earlier memory, decay and new evidence at the third choice.

## Reproduction

Use the committed [manifest](49zzcj-schedule.csv) and 49zzci replay. Run both blocks as in [49zzch](49zzch-live.md) using `--second-reversal`, then run `.venv/bin/python experiments/05_learning/49zzcj_second.py`. Each completed history is checkpointed. The public replay retains KC and MBON samples. Full sniff counts are compared at the fork during simulation.

[Trials](49zzcj-results.csv) · [Pairs](49zzcj-pairs.csv) · [Paths](49zzcj-paths.csv) · [Replay](49zzcj-replay.npz)
