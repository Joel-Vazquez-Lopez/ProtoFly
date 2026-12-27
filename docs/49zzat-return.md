# 49zzat · Matched side swap on fresh returns

## Plan before swapped observations

Take all eight episode 6 states for the retained MN9 policy of 49zzap. Hold the original neural seed, memory and order fixed and swap layout only. Use the same two sniffs and fixed right reader. Check scores to 1e-7 and verify unchanged memory. No walking, reward or update. Compare DM1 and DM4 separately. Call both missed DM1 returns layout-sensitive only if both switch from wrong to correct and each gains at least 0.1 in target margin. Report all correct-to-wrong changes. Require higher left margin on ≥3/4 DM1 states with mean difference ≥0.1 for consistent left advantage. Report the same test for DM4 and the two right MBON09 contributions. No controller change from these selected histories.

## Results

Both DM1 errors reversed on the left. History 5 rose from −1.050 to +0.486 and history 7 from −0.025 to +0.202. Conversely history 3 went from +0.195 to −0.030 on the right. All DM4 choices remained correct. Left advantage passed for both odours (DM1 +0.568 on average with 4/4 positive, DM4 +0.105 with 3/4 positive). In history 5 the two right MBON09 terms accounted for just +0.415 of the +1.535 shift. Other cells also matter.

[Matched margins and MBON09 terms](49zzat-results.csv) · [Swapped counts](49zzat-counts.npz). Run the [49zzap worker command](49zzap-live.md) on block 0 only using `--return-swap` instead of `--paired-taste`. Then run `.venv/bin/python experiments/05_learning/49zzat_return.py`.
