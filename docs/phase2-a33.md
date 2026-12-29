# A33 · Test direct inputs and activity-dependent recovery

## Plan before analysis

Use the A32 fixed upstream traces. For each nominated source alone and both together, omit its direct arrivals to the corresponding pair only after 4 s. Require ≥50% less DNge054 output or DNbe003 restored to ≥50% of pre-odour output over the final second on both seeds to flag a substantial direct effect. Reconstruct the CB0543 inputs and verify all output ticks first.

Independently screen the existing leaky adaptation equation on the two inhibitory types DNge054 and CB0543 using their own inputs. Start at zero, add the same 0.25, 0.5, 1 or 2 mV per spike to each, with 1 s decay throughout, including before and during odour. Use exact linear integration. No adaptation elsewhere. Feed the regenerated inhibitory outputs into DNbe003, then both types of descending output into the live A30 walking pair. All other arrivals remain fixed. Require exact zero-gain replication at all stages. Rank by the weakest final walking duration across seeds among gains retaining ≥12 pre-odour walking windows and producing ≥10 consecutive stopped windows immediately before final withdrawal in both histories. Break ties by lower gain. Require A32 restart criteria for a screen pass. If no gain qualifies for ranking, report failure. This approximate cascade cannot establish full-circuit recovery. Validate any candidate in the full brain without using stored spikes or environment-dependent switching.

## Results

All zero-gain controls matched. In isolated replay removing AL-AST1 and PLP096 arrivals together reduced final DNge054 from 129/121 to 48/45. Removing DNge054 and CB0543 arrivals together restored DNbe003 from 0/2 to 29/34. Neither single input passed on both histories.

No gain passed the walking screen. Both 0.25 and 0.5 mV were eligible but tied at zero walking windows on the weaker seed in the final second (the zero control also scored zero). The lower nonzero gain wins the tie. Only 0.5 mV produced some restart within one second on both seeds. Higher gains compromised stopping. Fixed inputs omit downstream feedback to the inhibitory neurons. The screening network construction warning refers to reading weights without simulating that object.

[Direct omissions](phase2-a33-direct.csv) · [Gain screen](phase2-a33-screen.csv)
