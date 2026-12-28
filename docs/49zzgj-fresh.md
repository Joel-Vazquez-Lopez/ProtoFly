# 49zzgj · Independent 12-target test and frozen MBON07 contribution

## Plan before schedule generation

Use new streams 516000 and 516001 with neural seeds starting at 516101. Repeat the 49zzcs schedule construction, verify 92 unique neural seeds disjoint from earlier published seed columns, and commit the schedule before simulation. Keep all eight histories, empty traces, three branches, two-spike feedback, body settings, reset protocol and calibrated reader. Restrict plasticity to the same 10,788 pairs at the 12 targets from 49zzgg. Check every weight, trace, score, choice, path and fork. No retuning.

Require minimum upright ≥0.8, 156/156 correct taste classifications, ≥20/24 acquisition, ≥7/8 final stable and ≥7/8 omission returns, ≥14/16 late per arm, ≥12/16 jointly correct late triples with ≥6/8 per initial reward and ≥1 per history. Report stronger retention separately (all gates, ≥15/16 triples and ≥23/24 acquisition).

Freeze right MBON07 root 720575940628783363 from 49zzgi. At episode two require its individual calibrated contribution to favor the rewarded odour strictly in ≥7/8 histories with ≥3/4 per initial reward. Report choices after dropping only its term at fixed spikes, on episode two and all late trials. Require at least two additional episode-two mistakes and two lost late triples for evidence of readout dependence. Do not equate omission of a readout term with loss of plasticity. If behavioral gates pass, compare a live matched arm freezing the candidate's 673 weights. Otherwise diagnose the failed gate before further intervention.

Use two low-priority workers on disjoint even and odd histories. Save and validate one archive per history. No network default changes.

## Results · behavioral replication passed, score dependence failed

All 92 distinct seeds were frozen in 3133012 before simulation. All 156 trajectories reached the chosen source. The designated source was reached in 136/156 trials. The four initial misses and 16 misses in the first two trials after a hidden switch account for all failures. Minimum upright was 0.9061. All 156 taste classifications were correct. The one-spike diagnostic also had zero errors.

Acquisition was 24/24, last stable choices and omission returns both 8/8. All three arms achieved 16/16 late successes and the joint score was 16/16, split 8/8 per initial reward. Both behavioral and stronger retention criteria passed. The earlier cohort selected the candidate. This schedule had fresh seeds and the same model assumptions.

The frozen right MBON07 contribution favored the rewarded odour in 7/8 second episodes (3/4 and 4/4). History 0 went against it. Removing only its coefficient at fixed spikes left all eight second choices correct, reduced late choices from 48/48 to 42/48 and reduced joint triples from 16/16 to 10/16. Four late misses were on move, one on omission and one on stay. No ties occurred. The prespecified dependence criterion failed because acquisition at episode two was unchanged. This score substitution does not simulate changes to learning.

Run the two blocks as in [49zzgg](49zzgg-live.md), replacing `--restricted-targets` with `--independent-targets`. Score via 49zzgj_fresh.py. [Schedule](49zzgj-schedule.csv) · [Trials](49zzgj-results.csv) · [Paths](49zzgj-paths.csv) · [Triples](49zzgj-triples.csv) · [Replay](49zzgj-replay.npz) · [Score terms](49zzgj-terms.csv) · [Summary](49zzgj-summary.csv)
