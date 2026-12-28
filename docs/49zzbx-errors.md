# 49zzbx · Can the false reward explain the late deficit?

## Plan before analysis

Use the audited 49zzbw CB0573 policy records. Locate every incorrect taste decision and flag only later rows in the same history and branch that could depend on it. A prefix error can affect both arms. Exclude the current choice because it precedes taste. Form an optimistic bound by scoring all potentially affected late choices as correct with unaffected arms fixed. If the bound cannot satisfy the late gates, prioritize action selection independently of sensory errors.

On returns at episode 6 and late offsets +2/+3 reconstruct each signed target-minus-alternative score from the frozen right MBON coefficients and exact recorded spikes to 1e-7. Group by cell type, reporting negative contributions and errors by target odour, side and slot separately. For each type count wrong choices that would reverse in a static calculation without its score, and correct choices lost, using the original first-slot tie rule. Count only unaffected decisions for ranking. Require at least half the unaffected errors reversed and at most one correct loss per phase to prioritize a type. Otherwise report distributed failure and the worst contributors without changing the reader. These are selected static contributions and cannot establish the behavioural effect of changing a cell.

## Results

The single false alarm could affect only history 1 move offsets +2 and +3. Even granting perfect results on both would raise late joint accuracy from 9/16 to **11/16**, below the required 12. The initial DM1 group would remain at 4/8. Neither missed return could depend on that error.

All nine missed choices across the two windows targeted DM1. The two returns were one left first and one right second. Of seven late misses, one was left first, three right first and three right second. Two of those right misses were potentially affected, one per slot. Every original margin reconstructed to tolerance.

Right MBON09 opposed four of five unaffected late misses. Dropping its score reversed three and cost one correct late decision. On returns it reversed one of two errors and cost none. MBON07 qualified only for returns, with one gain and one loss. No other type passed. This motivates a [cross-cohort test](49zzby-transfer.md), without changing the model.

[Bound](49zzbx-bound.csv) · [Decisions](49zzbx-decisions.csv) · [Type contributions](49zzbx-contributions.csv) · [Ranking](49zzbx-ranking.csv). Run `.venv/bin/python experiments/05_learning/49zzbx_errors.py` from the repository root.
