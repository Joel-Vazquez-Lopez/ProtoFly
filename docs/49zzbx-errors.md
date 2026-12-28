# 49zzbx · Can the false reward explain the late deficit?

## Plan before analysis

Use the audited 49zzbw CB0573 policy records. Locate every incorrect taste decision and flag only later rows in the same history and branch that could depend on it. A prefix error can affect both arms. Exclude the current choice because it precedes taste. Form an optimistic bound by scoring all potentially affected late choices as correct with unaffected arms fixed. If the bound cannot satisfy the late gates, prioritize action selection independently of sensory errors.

On returns at episode 6 and late offsets +2/+3 reconstruct each signed target-minus-alternative score from the frozen right MBON coefficients and exact recorded spikes to 1e-7. Group by cell type, reporting negative contributions and errors by target odour, side and slot separately. For each type count wrong choices that would reverse in a static calculation without its score, and correct choices lost, using the original first-slot tie rule. Count only unaffected decisions for ranking. Require at least half the unaffected errors reversed and at most one correct loss per phase to prioritize a type. Otherwise report distributed failure and the worst contributors without changing the reader. These are selected static contributions and cannot establish the behavioural effect of changing a cell.
