# 49u · Is the alternating control representative?

## Plan before analysis

49r and 49t present training pairs in left/right order. Alternating the rewarded odour therefore assigns DM1 reward on every left presentation and DM4 reward on every right presentation. Audit both datasets with all 20 ways of rewarding DM1 on three of the six training pairs and DM4 on the rest. On each pair exactly one odour earns reward. The six presentations per odour, direct reward bit, delayed hand-set 49m update and held-out pairs do not change. The unit of analysis is a schedule on this fixed dataset. These controls are dependent and do not provide 20 new biological replicates.

For each schedule compute the absolute difference in mean estimated input removal between DM1 and DM4. Require the worst balanced gap to stay below 5 percentage points, and the weaker of the two consistent-reward gaps to exceed it by ≥5 points. Report min, median, maximum and all schedules. Also report consistent reward gaps separately on each held-out side, requiring the correct sign on both sides for both reward assignments. This is supplementary. The original 10-point input gate and body and steering gates stand.

## Result · 26 December 2026

**Both datasets passed this supplementary control.** The 49t identity gaps still fail the original 10-point gate. A small control effect and a large enough rewarded effect are separate requirements.

| Data | Balanced min / median / max | Margin over worst | DM1 reward gap L / R | DM4 reward gap L / R |
|---|---:|---:|---:|---:|
| 49r | 0.004 / 0.137 / 0.733 | 14.36 | 17.25 / 12.93 | 16.49 / 15.86 |
| 49t | 0.037 / 0.162 / 0.536 | 5.19 | 5.99 / 5.46 | 8.60 / 9.58 |

All gaps are percentage points. Pairs are numbered in seed order, left then right. The remaining three pairs reward DM4. Run `python experiments/05_learning/49u_controls.py` after 49t to reproduce the [audit](../experiments/05_learning/49u_controls.py).

| DM1 reward pairs | 49r absolute gap | 49t absolute gap |
|---|---:|---:|
| 1, 2, 3 | 0.037 | 0.055 |
| 1, 2, 4 | 0.123 | 0.161 |
| 1, 2, 5 | 0.044 | 0.202 |
| 1, 2, 6 | 0.081 | 0.069 |
| 1, 3, 4 | 0.043 | 0.047 |
| 1, 3, 5 | 0.145 | 0.185 |
| 1, 3, 6 | 0.017 | 0.082 |
| 1, 4, 5 | 0.192 | 0.212 |
| 1, 4, 6 | 0.166 | 0.037 |
| 1, 5, 6 | 0.004 | 0.120 |
| 2, 3, 4 | 0.503 | 0.164 |
| 2, 3, 5 | 0.154 | 0.132 |
| 2, 3, 6 | 0.065 | 0.256 |
| 2, 4, 5 | 0.384 | 0.201 |
| 2, 4, 6 | 0.733 | 0.536 |
| 2, 5, 6 | 0.068 | 0.183 |
| 3, 4, 5 | 0.188 | 0.155 |
| 3, 4, 6 | 0.489 | 0.211 |
| 3, 5, 6 | 0.128 | 0.086 |
| 4, 5, 6 | 0.412 | 0.236 |
