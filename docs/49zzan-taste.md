# 49zzan · Can bilateral taste detection repair the two false negatives?

## Plan before intervention

Replay exactly the two MN9 false negatives in 49zzam, zero-based history 4 stay and 6 move, from the recorded state at +1. Require exact whole-brain sniff counts, original contact, MN9, choice, scores and paths within 1e-7. Use the existing CB0573 rule (at least one spike on each side) instead of MN9 from +1 through +3, with no future trace resets. Reuse the same neural seeds, layout and order. Rebuild every memory update and audit all paths. Confirm the original signed update from the starting trace. Only actual contact stimulation uses the reward assignment.

Require both initial taste errors corrected, all six taste classifications correct, all choices reached with minimum upright ≥0.8, the history 5 stay late miss rescued and all three existing late successes retained. Recalculate late pair totals by substituting only these four late decisions, leaving the opposite branches unchanged. Require ≥6/8 per initial target. This selected intervention can show sufficiency in two histories only. It cannot change the original verdict or evaluate a complete alternative policy. If it passes, test the fixed rule from the start on fresh paired histories. In either case separately investigate the side pattern with same-state layout swaps.

## Results

**Passed in the selected states.** Both starts reproduced the original whole-brain sniff counts, contacts, scores, paths and MN9 counts. Bilateral CB0573 counts were 30/40 and 34/44 when MN9 gave 24 and 28. All six physical contacts reached the intended patch, all six taste classifications were correct and minimum upright was 0.909. The missed history 5 stay choice at +2 changed from margin −0.060 to +0.206. The three other late successes survived. Substituting these outcomes gives 6/8 and 7/8 late pairs by initial target, 13/16 overall. These are conditional totals. The original 49zzam failed. [Fresh comparison](49zzap-live.md).

[Records](49zzan-results.csv) · [Paths](49zzan-paths.csv) · [Replay](49zzan-replay.npz). Use the two [49zzam worker commands](49zzam-replication.md) with `--taste-replay` replacing `--replicate`, then run `.venv/bin/python experiments/05_learning/49zzan_taste.py`. Path trial is the intervention row index. Trial in the records refers to the source archive.
