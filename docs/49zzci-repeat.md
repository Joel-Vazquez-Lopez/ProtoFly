# 49zzci · Independent replication of spike-only feedback and choice

## Plan before scheduling

Repeat 49zzch unchanged on eight fresh histories using base 504000, placement 504001 and first neural seed 504101. Require 84 disjoint seeds and commit the schedule before simulation. Keep the 49zzcg coefficients, neural input mapping, reader rules, reinforcement, memory, walking and branch protocol unchanged. Require all 49zzch integrity checks. Score after all histories finish. Report every 49zzbw behavioural and taste gate per policy separately and first post-switch paired successes. Do not pool cohorts.

Replication of absolute performance requires that the frozen proxy pass every absolute gate again. A comparative pass still requires no loss in acquisition or returns, no increase in taste errors and at least two more late pairs than baseline. A tie at ceiling still fails comparison. Do not automatically replace the existing policy. If absolute performance replicates, design a second unpredictable reward reversal with carried memory and matched stay controls as the next stress test. Otherwise diagnose the first failed gate before further live testing.

## Reproduction

The [84-seed manifest](49zzci-schedule.csv) verified before simulation. Each initial reward has two early and two late switches. Run the two 49zzch recording commands with `--repeat-proxy` instead of `--proxy-control`. Score after completion using `.venv/bin/python experiments/05_learning/49zzci_repeat.py`. The two cohorts use the same coefficient file.
