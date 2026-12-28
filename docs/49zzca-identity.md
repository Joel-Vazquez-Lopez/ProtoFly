# 49zzca · Does symmetric sampling preserve odour identity in KC activity?

## Conditional plan before scoring

If 49zzbz fails, separate loss of odour identity, presentation order and a shift in output scores using the same paired 72 records. Use raw KC counts only. Estimate one fixed mean DM1 minus DM4 vector using only the 40 episodes 2–6 from 49zzw, aligning by the presented odour. Do not use correct choices, reward labels or 49zzbw/49zzbz outcomes to form it. Compare each sample pair by projecting first minus second KC counts on that vector. A positive projection indicates DM1 first. Ties are failures. This is a supervised diagnostic of information availability and cannot drive the learner.

Require ≥95% identity accuracy on both sets, ≥90% per order on symmetric samples, and at most two additional identity errors overall to call identity retained. Report median signed projections relative to the original and the right MBON target score margins by target and order. Flag an order effect if one order accounts for ≥75% of at least four new errors. If identity is retained, compute paired trial changes in the reward margin decomposed by right MBON type, verifying sums within 1e-7. Prioritize a type only if removing its change alone from symmetric scores would recover at least half the new errors while costing at most one correct symmetric choice. Otherwise keep the original sampling and consider a separate memory-versus-reader test. No policy change.

## Results

Both conditions gave 72/72 correct identity comparisons, 36/36 in each presentation order. Median signed projection changed from 5,804.9 to 6,042.6125. The two new errors were split between orders, below the minimum count for an order effect. Both involved DM1. Mean right MBON target margins by first/second slot changed from 0.148/0.183 to 0.145/0.138 on DM1 and from 0.632/0.531 to 0.690/0.545 on DM4.

All score changes reconciled. Restoring just MBON07's original score contribution would recover one of those two errors at a cost of three other choices. Restoring MBON09 would recover one and cost five. No type qualified. The diagnostic demonstrates accessible identity information. [49zzcb](49zzcb-memory.md) tests whether the stored trace favored the target.

[Projections](49zzca-identity.csv) · [Terms](49zzca-terms.csv) · [Summary](49zzca-summary.csv). Run `.venv/bin/python experiments/05_learning/49zzca_identity.py`.
