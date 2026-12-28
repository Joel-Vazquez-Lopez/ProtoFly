# 49zzcf · Is the control advantage present at the same memory state?

## Plan before analysis

Use the full 49zzce records. On each policy's archived counts and trace, compute both original right MBON and all-target efficacy scores. Require exact reproduction of the respective live choices, scores within 1e-7, and identical sample counts at identical states. Count identical versus distinct pre-choice memories per matched episode and arm. Separate initial ties, acquisition, omission, returns, final pre-switch encounters and late paired decisions. Compare changes on episodes 2–6 and late offsets, both by odour and recorded policy. Never pool shared histories as extra independent evidence.

A same-state reader advantage requires that on both banks the efficacy choice recover ≥75% of spike errors on episodes 2–6 and late choices combined with no correct choices lost, with at least half the spike policy's errors occurring at identical policy memories. Report the first disagreement in each history and whether it altered the stored trace. If passed, prioritize a spike-only proxy for the reference computation. Otherwise locate the first stage of feedback divergence. The reference reader remains engineered.

## Results

**All 116 matched decisions had identical traces before and after the update.** Both banks produced the same cross-scores. Within the 72 prespecified decisions, the spike reader got 28/36 DM1 and 36/36 DM4. The reference rule recovered all eight misses and lost none. All eight were right DM1. They comprised two acquisition errors, one return and five late errors. The eight gains are counted once. A ninth gain occurred on episode 7 of a longer prefix outside the selected window.

The first disagreements by history were 0 at prefix episode 6, 1 at episode 1, 2 at episode 2, 4 at stay episode 10, 5 at move episode 8, 6 and 7 at episode 1. History 3 had none. No first disagreement changed the stored trace. At a first post-switch offset the readers each got 13/16 individual choices with two gains and two losses.

The update uses a signed difference of the two observations. With correct feedback on a non-omission choice, choosing the other patch reverses both the contrast and the reinforcement sign. The product is unchanged. This explains how the histories can remain matched despite different choices. It does not imply the same property for omissions or incorrect feedback.

[Cross-scores](49zzcf-cross.csv) · [Spike-only approximation](49zzcg-proxy.md). Run `.venv/bin/python experiments/05_learning/49zzcf_advantage.py`.
