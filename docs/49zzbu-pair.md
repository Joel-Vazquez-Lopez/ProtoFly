# 49zzbu · Does bilateral CB0573 detection depend on the CB0473 pair?

## Conditional plan before replication scoring

The two leading nonstimulated positive predecessors in 49zzbp are left CB0473 …290 and right CB0473 …294 at both targets. Neither alone reached the 49zzbt dominance rule. As a separate pair hypothesis require both to pass the signed positive response criterion and together account for ≥50% of positive gains at each target in 49zzbs. Also require CB0573 to pass the 49zzbs subtype test. Otherwise defer disconnection.

If both conditions hold, repeat the 16 49zzbp trials from 49zzw. Only during contact, set the four CB0473 to CB0573 weights to zero. Verify the four original weights against 49zzbt, zero values and restoration in a finally block. Require 49zzbp approach checks and report selected sensory counts, upstream pair counts, CB0573, MN9 and PAM effects versus the same intact trials. Require each selected receptor count unchanged, or flag feedback and withhold a clean comparison.

Call detection dependent under the model if intact LB3c passes and the cut loses detection in ≥7/8 LB3c trials (≥3/4 per initial reward) with ≤1/8 LB3d positives. Separately report attenuation per side if at least half the LB3c spikes disappear in ≥7/8 pairs with ≥3/4 per initial reward. If the combined cut removes detection, prioritize an independent panel test before considering a behavioural readout. A failed cut would motivate a search for redundant drive. Do not change the default controller or infer independent necessity of either source.

## Results

**The paired disconnection passed the dependence criterion.** Both replication prerequisites held. All 16 approaches verified. The four original weights matched 39, 37, 50 and 46 signed contacts times the model unit. Each was zero during contact and restored afterward. Early and late spike counts of every selected sensory cell matched the intact records exactly.

Bilateral CB0573 detection fell from 8/8 to 1/8 on LB3c, losing 4/4 histories initially rewarded on DM1 and 3/4 on DM4. History 3 retained 11 left and one right spike. LB3d remained at zero detections. Both sides lost at least half the LB3c response in all eight histories.

| LB3c mean spikes | Intact | Four edges removed |
|---|---:|---:|
| CB0473 left / right | 63.75 / 57.25 | 60.375 / 54.125 |
| CB0573 left / right | 31.25 / 21 | 9.375 / 0.125 |
| MN9 | 12.625 | 9.5 |
| PAM early / late | 8.375 / 72.375 | 7.375 / 72.75 |

The changes upstream show recurrent feedback. This test establishes dependence of the model readout on the joint intervention under these inputs. It cannot isolate the necessity of a particular cell or establish dopamine-mediated learning. On LB3d the CB0473 pair remained silent and all reported readouts were unchanged. Continue with [receptor subsets](49zzbv-subsets.md).

[Paired counts](49zzbu-contacts.csv). Add `--pair-cut` to both 49zzbp recording commands and run `.venv/bin/python experiments/05_learning/49zzbu_pair.py`.
