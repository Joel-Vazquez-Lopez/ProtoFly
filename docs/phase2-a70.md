# A70 · Reject isolated walking bursts during sustained bilateral input

## Plan before analysis

A69 found three upright pause misses dominated by active commands. Test a causal command-only change before any new body replay. Keep the A56 recurrent forward gate running in the background. Use the same completed 50 ms receptor windows used by A54. When bilateral total ≥1 spike per receptor and absolute left-right contrast divided by total is below 0.4, count that sample as ambiguous. After three ambiguous samples in the latest four, suppress walking as long as that count persists and the current sample is ambiguous. Release immediately on a clear or absent signal. Do not change steering. This uses no schedule, side choice, reward or upcoming input.

Compare all 16 A57 recordings with A56. Require ≥15/16 final weak windows with no walking during their last 500 ms, ≥15/16 timely command sequences under A57, no changes during silent receptor windows, ≤2% loss of strong walking samples and no additional entirely missed strong epochs. Report the exact changed windows, affected histories and command counts. Also evaluate on 16 earlier A55 recordings as a development cross-check. Do not retrain. This is a decoder study. Body testing requires a separate protocol.
