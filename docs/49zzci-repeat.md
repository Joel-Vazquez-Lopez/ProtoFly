# 49zzci · Independent replication of spike-only feedback and choice

## Plan before scheduling

Repeat 49zzch unchanged on eight fresh histories using base 504000, placement 504001 and first neural seed 504101. Require 84 disjoint seeds and commit the schedule before simulation. Keep the 49zzcg coefficients, neural input mapping, reader rules, reinforcement, memory, walking and branch protocol unchanged. Require all 49zzch integrity checks. Score after all histories finish. Report every 49zzbw behavioural and taste gate per policy separately and first post-switch paired successes. Do not pool cohorts.

Replication of absolute performance requires that the frozen proxy pass every absolute gate again. A comparative pass still requires no loss in acquisition or returns, no increase in taste errors and at least two more late pairs than baseline. A tie at ceiling still fails comparison. Do not automatically replace the existing policy. If absolute performance replicates, design a second unpredictable reward reversal with carried memory and matched stay controls as the next stress test. Otherwise diagnose the first failed gate before further live testing.

## Reproduction

The [84-seed manifest](49zzci-schedule.csv) verified before simulation. Each initial reward has two early and two late switches. Run the two 49zzch recording commands with `--repeat-proxy` instead of `--proxy-control`. Score after completion using `.venv/bin/python experiments/05_learning/49zzci_repeat.py`. The two cohorts use the same coefficient file.

## Results

Both readers passed every absolute gate. The proxy replicated its first result on disjoint histories. It gained three late pairs but lost one return after omission. The comparative gate therefore failed. Keep the existing default.

| Reader | Acquisition | Omission | Return | Last stable | Paired +1 | Late DM1 / DM4 by initial reward |
|---|---|---|---|---|---|---|
| Original | 22/24 | 8/8 | 8/8 | 7/8 | 4/8 | 6/8 and 7/8 |
| Frozen proxy | 24/24 | 8/8 | 7/8 | 7/8 | 4/8 | 8/8 and 8/8 |

The missed return was history 3, episode 6, with DM4 on the right sampled second. It was also the last stable trial there. Each reader reached its chosen source 116/116 times with no score ties. Each classified contact correctly 116/116 times including 16/16 fork contacts. Minimum upright was 0.909. The 232 physical trials include matched controls and repeated measurements from eight histories.

The proxy acts on spikes but its coefficients were fitted against an engineered efficacy reference. Bilateral CB0573 detection and the signed memory update are hand-set. This leaves native reinforcement unresolved. [Second reversal](49zzcj-second.md) carries forward the moved branches.

[Summary](49zzci-summary.csv) · [Original pairs](49zzci-pairs-0.csv) · [Proxy pairs](49zzci-pairs-1.csv) · [Trials](49zzci-results.csv) · [Paths](49zzci-paths.csv) · [Replay](49zzci-replay.npz)
