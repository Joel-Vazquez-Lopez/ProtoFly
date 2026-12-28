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

## Results

**Both policies passed every absolute criterion. The proxy missed the comparative gate.** Both achieved 16/16 late pairs, so the required two-pair improvement was impossible in this cohort. No default change. All 232 physical trials passed the routing, memory, score, fork and path checks, with no score ties and every chosen patch reached. Both policies used CB0573 feedback and had 116/116 correct taste labels and 16/16 correct fork labels.

| Measure | Right MBON reader | Frozen proxy |
|---|---:|---:|
| Minimum upright | 0.8992 | 0.9090 |
| Acquisition | 22/24 | 24/24 |
| Omission choices | 7/8 | 8/8 |
| Returns DM1 / DM4 | 3/4 · 4/4 | 4/4 · 4/4 |
| Last before switch | 7/8 | 8/8 |
| First post-switch pairs | 5/8 | 6/8 |
| Late pairs by initial DM1 / DM4 | 8/8 · 8/8 | 8/8 · 8/8 |
| Minimum per history | 2 | 2 |

On episodes 2–6, the original scored 10/10 left and 6/10 right DM1. The proxy scored 10/10 on each. DM4 was 10/10 on each side under both policies. The proxy made its decisions using only observed counts. Its coefficients still came from reference-supervised calibration and the update remains hand-set. The first unexpected switch cannot be predicted from the contact that has yet to occur. Perfect late performance does not imply immediate adaptation.

[Records](49zzch-results.csv) · [Paths](49zzch-paths.csv) · [Replay](49zzch-replay.npz) · [Summary](49zzch-summary.csv) · [Original pairs](49zzch-pairs-0.csv) · [Proxy pairs](49zzch-pairs-1.csv) · [Replication](49zzci-repeat.md).
