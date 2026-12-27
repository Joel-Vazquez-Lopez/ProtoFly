# 49zzat · Matched side swap on fresh returns

## Plan before swapped observations

Take all eight episode 6 states for the retained MN9 policy of 49zzap. Hold the original neural seed, memory and order fixed and swap layout only. Use the same two sniffs and fixed right reader. Check scores to 1e-7 and verify unchanged memory. No walking, reward or update. Compare DM1 and DM4 separately. Call both missed DM1 returns layout-sensitive only if both switch from wrong to correct and each gains at least 0.1 in target margin. Report all correct-to-wrong changes. Require higher left margin on ≥3/4 DM1 states with mean difference ≥0.1 for consistent left advantage. Report the same test for DM4 and the two right MBON09 contributions. No controller change from these selected histories.
