# 49zzbn · Does distributing the same taste stimulus across sides recruit PAM?

## Plan before recording

All 20 reference cells are annotated left. Make a diagnostic 10-left, 10-right panel. Replace 1 LB3b, 4 LB3c, 3 LB3d and 2 LB4b reference cells with right cells of identical type and signed-output presence. Iterate reference roots in ascending ID within type and choose the smallest available compatible right ID. Keep each replaced cell's original Poisson stream index. This matches the nominal 20 × 100 Hz and 18 signed-output sources. Report actual spikes. Annotations include mixed taste subtypes, so this is a laterality control for an existing list, not validation of receptor identity.

Repeat all 16 49zzw forks with the original memory, odour, seed and movement. Keep the original setup through approach. At contact switch the taste targets and transfer the zero refractory period from replaced to replacement cells, preserving other parameters. Verify whole-brain sniff counts, scores and paths to 1e-7, choice and contact. Check empty MN9 and early and late whole-brain counts against 49zzah. If mismatched, report and separate any change on empty before drawing conclusions. Record actual MN9, bilateral CB0573, CB0643, both downstream PAM10 cells and all PAM spikes and 1 ms voltages. Keep the live controller unchanged.

Apply the full 49zzah spike gate to the whole population and report each hemisphere separately. Require positive late paired differences ≥7/8 with ≥3/4 per initial reward, ≥10% active on ≥6 sugar trials and mean active fraction increase ≥0.05. Secondary voltage criterion is ≥0.1 mV mean gain with the same direction rule. Also report single PAM cells gaining ≥1 spike on average with the direction rule, bilateral CB0573 detection (>0 on both), and MN9 ≥30 versus delivery. Require 16/16 correct per taste rule. Compare with the original panel without tuning. Only a population spike pass warrants independent replication. If it fails, trace any reliable individual response or the earliest loss of taste activity. A single substitution panel confounds side with identity.

## Results

All 16 approaches verified. Empty MN9, early and late whole-brain counts matched exactly in all eight histories. The two workers were temporarily staggered during a slowdown. No trial was dropped. Late sensory spike totals averaged 1,804.25 on reference sugar and 1,788.5 on balanced sugar, including 900 right spikes on the balanced panel. Both panels averaged zero on empty.

**Bilateral CB0573 detected 16/16 contacts. MN9 detected 3/8 sugar contacts and rejected 8/8 empty contacts.** Mean MN9 on sugar fell from 111.625 to 22.25, empty remained 12.25. Mean left/right CB0573 on sugar fell from 40.875/48.5 to 17.375/9.375. Both cells remained silent on empty. CB0643 and both PAM10 targets remained silent throughout the late windows.

| Balanced population | Late empty / sugar spikes | Spike wins | Active on sugar | Mean voltage shift (mV) | Voltage wins |
|---|---:|---:|---:|---:|---:|
| All | 73.75 / 77.625 | 4/8 | 2.44% | +0.00225 | 3/8 |
| Left | 21.75 / 24.375 | 6/8 | 1.62% | +0.00871 | 5/8 |
| Right | 52 / 53.25 | 5/8 | 3.27% | −0.00425 | 3/8 |

No spike or voltage criterion passed. No individual PAM passed the late spike rule. The first 100 ms saw a rise from 7.125 to 9.75 total spikes in 7/8 pairs, motivating a [separate exploratory check](49zzbr-onset.md). The [route comparison](49zzbo-routes.md) uses the planned late window.

[Mapping](49zzbn-panel.csv) · [Contacts](49zzbn-contacts.csv) · [Cells](49zzbn-cells.csv) · [Summary](49zzbn-summary.csv). Run `PYTHONPATH=src .venv-body/bin/python experiments/05_learning/49zv_taste.py --block 0 --bilateral-probe` and repeat for block 1. Then run `.venv/bin/python experiments/05_learning/49zzbn_balanced.py`.
