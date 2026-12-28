# 49zzgj · Independent 12-target test and frozen MBON07 contribution

## Plan before schedule generation

Use new streams 516000 and 516001 with neural seeds starting at 516101. Repeat the 49zzcs schedule construction, verify 92 unique neural seeds disjoint from earlier published seed columns, and commit the schedule before simulation. Keep all eight histories, empty traces, three branches, two-spike feedback, body settings, reset protocol and calibrated reader. Restrict plasticity to the same 10,788 pairs at the 12 targets from 49zzgg. Check every weight, trace, score, choice, path and fork. No retuning.

Require minimum upright ≥0.8, 156/156 correct taste classifications, ≥20/24 acquisition, ≥7/8 final stable and ≥7/8 omission returns, ≥14/16 late per arm, ≥12/16 jointly correct late triples with ≥6/8 per initial reward and ≥1 per history. Report stronger retention separately (all gates, ≥15/16 triples and ≥23/24 acquisition).

Freeze right MBON07 root 720575940628783363 from 49zzgi. At episode two require its individual calibrated contribution to favor the rewarded odour strictly in ≥7/8 histories with ≥3/4 per initial reward. Report choices after dropping only its term at fixed spikes, on episode two and all late trials. Require at least two additional episode-two mistakes and two lost late triples for evidence of readout dependence. Do not equate omission of a readout term with loss of plasticity. If behavioral gates pass, compare a live matched arm freezing the candidate's 673 weights. Otherwise diagnose the failed gate before further intervention.

Use two low-priority workers on disjoint even and odd histories. Save and validate one archive per history. No network default changes.
