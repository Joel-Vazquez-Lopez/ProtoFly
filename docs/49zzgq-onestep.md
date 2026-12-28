# 49zzgq · Fresh first-update decisions

## Plan before generating the schedule

Use 16 new histories with eight per initial reward, two copies of every layout and sniff order combination per reward and episode, shuffled independently with stream 517000. Freeze distinct seeds 517101–517132, check published seed columns, and commit before simulation. Each history has one empty-memory approach and contact, followed by four matched episode-two sniff decisions with the same seed, trace, order, layout and reset. Apply the 49zzgj baseline, 49zzgk first freeze, 49zzgm second freeze and 49zzgo joint freeze. No second walk or second reinforcement. Verify the four masks, trace computation, path, contact, stimulation, reader and scores. Reproduce the four existing episode-two samples from 49zzgj history 0 before new trials. Keep the two-spike rule. Use two low-priority workers on disjoint histories.

Require perfect first-contact taste and chosen-source arrival, minimum upright ≥0.8, and ≥14/16 correct baseline decisions with ≥7/8 per initial reward. Call the early joint-specific loss replicated descriptively if ≥3 histories are wrong only under the joint freeze while baseline and both singles are correct. Require ≥2 more such losses on DM1 than DM4 for the direction to repeat. Report a two-sided Fisher exact comparison by initial reward, requiring p ≤0.05 for directional evidence. Also test both single versus joint accuracy contrasts by two-sided within-history exact sign swaps, with p ≤0.025 on each for joint statistical support. Report previous reward receipt, layout, order, margin and accuracy. These are isolated second decisions, not a full reversal cohort. No post hoc seed exclusions.

## Results · early loss pattern did not replicate

All four archived controls reproduced the recorded KC and MBON samples exactly before the new trials. The 16 new histories used 32 distinct seeds frozen in dc38871. Every first walk reached the chosen source. Minimum upright was 0.9090, nine first encounters delivered reward and all 16 taste classifications were correct. Each second decision reused its history's incoming memory across all four interventions. No second walk or taste was simulated.

| Second choice | DM1 | DM4 | Total |
|---|---:|---:|---:|
| 12-target baseline | 8/8 | 8/8 | 16/16 |
| First frozen | 6/8 | 8/8 | 14/16 |
| Second frozen | 6/8 | 8/8 | 14/16 |
| Both frozen | 7/8 | 6/8 | 13/16 |

Only histories 11 and 15 missed exclusively under the joint freeze. Both had DM4 rewarded, opposite the original pattern. The DM1 miss in history 12 also occurred under the second freeze. Neither the three-miss replication criterion nor the DM1 criterion passed. Fisher p = 0.467. Both single versus joint accuracy tests gave p = 1. This is a one-contact test and cannot settle later reversal performance.

Run `PYTHONPATH=src .venv-body/bin/python experiments/05_learning/49zv_taste.py --block 0 --two-spike-events --first-update` then repeat with block 1. Score with 49zzgq_onestep.py. Replay order is history, then initial contact, baseline, first freeze, second freeze and joint freeze for the neural arrays. [Schedule](49zzgq-schedule.csv) · [Replay](49zzgq-replay.npz) · [Trials](49zzgq-trials.csv) · [Tests](49zzgq-summary.csv)
