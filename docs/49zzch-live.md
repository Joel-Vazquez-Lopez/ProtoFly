# 49zzch · Does the frozen spike proxy work in the live loop?

## Plan before scheduling

Use a fresh 49zzw schedule with base 503000, placement 503001 and first neural seed 503101. Require 84 distinct nonoverlapping seeds and commit before simulation. Repeat 49zzce with the original right MBON reader as policy 0 and the frozen 49zzcg coefficients as policy 1, replacing only the reference score. Use all 30 MBON counts and left and right KC totals from each sample. Verify ordered root identities. No retraining, thresholds, reference weights or traces in the decision function. Continue the existing plasticity and externally implemented update driven by bilateral CB0573 and the full LB3c/LB3d stimulus protocol.

Run separate physical trials and memories for both policies on all histories and branches. Require exact sniff counts at matched states and forks, score reconstruction within 1e-7, exact choices, updates, stimulus checks and path audit as in 49zzce. Score after all histories finish. Apply every 49zzbw absolute behavioural and taste gate per policy. To advance the proxy require all absolute gates, no loss in acquisition or returns, no increase in taste errors and at least two additional late joint pairs over the original reader. Report ties, first post-switch paired successes and early choices per side and odour separately. If absolute gates pass, seek independent replication before adoption. If they fail, identify the first failure without tuning on these outcomes.

## Reproduction

The [84-seed schedule](49zzch-schedule.csv) verified before simulation. Each initial odour has two histories per timing. Use the fixed 49zzcg coefficients and the original sample windows. The simulation computes the proxy score from 32 spike counts. An independent implementation reconstructs the scores from the public replay.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
for block in 0 1; do
  nice -n 8 .venv-body/bin/python experiments/05_learning/49zv_taste.py --block "$block" --proxy-control
done
.venv/bin/python experiments/05_learning/49zzch_live.py
```
