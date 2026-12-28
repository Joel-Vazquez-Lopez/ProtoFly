# 49zzgk · Freeze incoming KC weights to one right MBON07

## Plan before simulation

Replay the eight independent 49zzgj histories live using the identical schedule and the 12-target protocol, except that the 673 KC edges ending at right MBON07 720575940628783363 remain at scaled baseline. The other 10,115 selected edges still use the recorded rule. Keep the candidate's output and the entire calibrated score intact. Check exact mask exclusion, weights on every sample episode, matching first episodes including paths and exact episode-two incoming traces. Verify all forks, choices, scores and updates.

Apply all behavioral and retention gates of 49zzgj unchanged. For evidence of a behavioral contribution require correct taste on all contacts, all trajectories reaching their chosen source, minimum upright ≥0.8, and a drop of ≥2 acquisition hits or ≥2 late joint triples versus 49zzgj. Require losses in ≥2 distinct histories for the affected endpoint. Report initial reward directions, matched decisions, first divergence, and differences from the six late errors predicted by the fixed-score substitution. Separate net losses from changed decisions after a divergent experience. A pass of retention means this single target's plasticity is dispensable under this protocol, not that its spikes are irrelevant. A failure without the behavioral contribution gate is inconclusive.

If acquisition holds but late performance falls, locate the first split before reward histories diverge. If retention passes, consider a joint test of the two previously ranked right MBON07 cells. Preserve the baseline archives, use two low-priority workers on separate histories and make no default changes.

## Results · behavioral contribution passed, retention failed

The first two workers applied the correct 11-target restriction but passed the original 12-target list to the archive writer. The validator stopped both before any history was saved. The recorder was corrected and its format checked against all eight baseline files in memory. Both blocks reran on the same seeds. Only the verified reruns contribute to these results.

All 156 live trials completed. The first observations, paths, scores, choices and episode-two incoming traces matched 49zzgj. All paths reached their chosen source, minimum upright was 0.9090 and the two-spike rule classified all 156 contacts correctly. The old one-spike diagnostic would have made four errors. The candidate remained in the reader, and 10,115 other KC connections retained plasticity.

| Outcome | 12 targets | Freeze right MBON07 |
|---|---:|---:|
| Designated source | 136/156 | 117/156 |
| Episode two | 8/8 | 8/8 |
| Acquisition | 24/24 | 21/24 |
| Last stable | 8/8 | 8/8 |
| Return after omission | 8/8 | 7/8 |
| Late move / omit / stay | 16 / 16 / 16 | 12 / 13 / 12 |
| Late triples | 16/16 | 8/16 |
| Late triples by initial DM1 / DM4 | 8 / 8 | 4 / 4 |

There were three acquisition losses in two histories (10/12 DM1 and 11/12 DM4 correct) and eight joint losses across six histories. Twenty formerly correct choices became wrong and one formerly wrong choice became correct. Only two of 11 late errors coincided with the six fixed-output predictions. The first differing decision in archive order was history 0 episode 3. See [49zzgl](49zzgl-first.md) for prior feedback and score checks.

This establishes a contribution of the 673 incoming plastic connections under this model and schedule. It does not show that the candidate alone suffices, that its effect is unique among similarly connected cells, or that dopamine drove learning. The somatic spike readout, feedback gate and episode resets remain engineered.

Run both blocks as in [49zzgg](49zzgg-live.md), replacing `--restricted-targets` with `--freeze-leader` after 49zzgj. Run 49zzgk_freeze.py. [Trials](49zzgk-results.csv) · [Paths](49zzgk-paths.csv) · [Replay](49zzgk-replay.npz) · [Triples](49zzgk-triples.csv) · [Paired changes](49zzgk-comparison.csv) · [Summary](49zzgk-summary.csv)
