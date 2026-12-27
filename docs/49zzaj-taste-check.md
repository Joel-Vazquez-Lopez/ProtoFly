# 49zzaj · Does the bilateral CB0573 response generalize to other contacts?

## Plan before analysis and replays

In 49zzai the CB0573 pair fired on every sugar contact and never on matched empty contacts. This is post-selection. Freeze the two roots 720575940625867056 (left) and 720575940631349335 (right). Test whether at least one spike on each side in the last 900 ms identifies delivered sugar. The bilateral rule and one-spike cutoff are engineering choices. This is an upstream taste observation, not a dopamine signal.

First count false positives over all 232 sugar-free 49zzw sniff windows. Require zero. Independently of that result replay episodes 2 and 5 from all eight histories using their recorded traces and seeds. These include the known MN9 false negative and eight omissions. Require exact sniff counts, original path and scores within 1e-7, original choice, contact and exact MN9. Measure both cells for every episode. Require 8/8 correct sugar detections and zero false positives at all eight omissions, including the previously missed contact. Report per side, compare MN9 at 30 and show all failures. Verify actual delivery counts and report a design mismatch if they differ. No change to memory. This uses different episodes from the discovery fork but shares histories. Passing would motivate a fresh paired live test with the taste rule alone changed. It cannot establish native reinforcement.

## Results

**Passed the replay screen.** All 16 replays verified. Both cells were silent throughout 232 sugar-free sniff windows and all eight omissions. Both fired at all eight sugar contacts. Left counts ranged from 25 to 45 spikes and right counts from 36 to 52. On history 8 the cells fired 25 and 36 times while MN9 fired 21 times, below its threshold of 30. CB0573 classified 16/16 and MN9 15/16. This one corrected error comes from previously observed histories. It does not show improvement on fresh decisions.

[Contact counts](49zzaj-contacts.csv) · [Sniff counts](49zzaj-sniffs.csv). Repeat the [49zzah commands](49zzah-reward.md) with `--taste-check` instead of `--reward-probe`, then run `.venv/bin/python experiments/05_learning/49zzaj_taste_check.py`.
