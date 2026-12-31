# A70 · Reject isolated walking bursts during sustained bilateral input

## Plan before analysis

A69 found three upright pause misses dominated by active commands. Test a causal command-only change before any new body replay. Keep the A56 recurrent forward gate running in the background. Use the same completed 50 ms receptor windows used by A54. When bilateral total ≥1 spike per receptor and absolute left-right contrast divided by total is below 0.4, count that sample as ambiguous. After three ambiguous samples in the latest four, suppress walking as long as that count persists and the current sample is ambiguous. Release immediately on a clear or absent signal. Do not change steering. This uses no schedule, side choice, reward or upcoming input.

Compare all 16 A57 recordings with A56. Require ≥15/16 final weak windows with no walking during their last 500 ms, ≥15/16 timely command sequences under A57, no changes during silent receptor windows, ≤2% loss of strong walking samples and no additional entirely missed strong epochs. Report the exact changed windows, affected histories and command counts. Also evaluate on 16 earlier A55 recordings as a development cross-check. Do not retrain. This is a decoder study. Body testing requires a separate protocol.

## Results

A57 clean pauses improved from 11 to 13 of 16. Timely sequences rose from 10 to 12. Both fell short. Strong walking fell from 1,059 to 1,048 samples, with two missed epochs unchanged. A55 reached 16/16 on both measures from 15/16, with 428 strong samples and one missed epoch unchanged. No silent windows changed. No body run for this rule.

[Changes](phase2-a70-changes.csv) · [Histories](phase2-a70-histories.csv) · [Analysis](../experiments/06_autonomy/ambiguity.py)
