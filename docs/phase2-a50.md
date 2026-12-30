# A50 · Separate residual inhibition from changed network input

## Plan before analysis or simulation

Recreate the 16 A49 runs with extra input capture using at most two low-priority workers. Require exact agreement with A49 selected spikes, pulses and synapse records. Pair with A48 inputs for the same eight seeds in both orders. For each input history replay bilateral DNg100 with its reciprocal connections live. Keep all other spikes, including steering, fixed to that history. Cross both input histories with static direct inhibition and A49 depression from rest (60% depletion, 80 ms recovery). Require all intact A48 and depressed A49 forward spike ticks to match, plus the published walking and joint totals per run. Reproduce the A48 direct omission. Also test depression delivered only during the strong cue on A48 inputs, tracking availability from rest. This timing control is diagnostic only.

Partition the A48 direct-omission to A49 strong walking deficit in order, first restoring residual inhibition during the strong cue, then applying depression outside the cue too, then switching all external spike trains to A49. Report signed paired differences and totals. Call a component dominant if it explains ≥60% of the total walking-window deficit and reduces walking in ≥12/16 comparisons. Report opposite effects and per-order results. Treat the decomposition as order dependent. Record forward spikes, A48 restoration, joint walking and correct raw direction, and the unchanged A49 stop and restart criteria. For the 11 A49 pause failures, call a local effect reproducible on original inputs if continuous depression breaks ≥8 of those same pauses. Test whether static inhibition on A49 inputs restores ≥8 of those 11. Report the two tests separately. No tuning, controller change or physical navigation claim.

## Results

**Residual inhibition explained 165 of the 211 missing strong walking windows (78.2%).** It reduced walking in all 16 comparisons and passed the dominance criterion. The estimates below apply to this order of substitutions and these eight paired histories. They do not measure independent biological contributions.

| External spike history | Direct inhibition | Strong forward spikes | Walking / 320 | Walking with correct direction / 320 | Forward restored / 16 | Full pause / 16 | Timely restart / 16 |
|---|---|---:|---:|---:|---:|---:|---:|
| Original | Static | 46 | 22 | 15 | 0 | 16 | 16 |
| Original | Omitted during strong cue | 1,314 | 313 | 248 | 13 | 16 | 16 |
| Original | Depression during strong cue only | 555 | 148 | 113 | 0 | 16 | 16 |
| Original | Continuous depression | 555 | 148 | 113 | 0 | 0 | 0 |
| A49 | Continuous depression | 426 | 102 | 75 | 0 | 5 | 5 |
| A49 | Static | 50 | 22 | 15 | 0 | 14 | 14 |

### Strong walking

The residual inhibition step cost 90 windows in A39 order and 75 in A42. Extending depression outside the strong cue changed strong walking by zero in every trial. Switching to A49 external inputs cost another 10 and 36 windows respectively (21.8% overall). This reduced walking in 12 runs, left one unchanged and improved three, including a 13-window gain for 639005 in A39. Only the residual step met both dominance thresholds.

### Stopping

On original inputs continuous depression broke all 16 pauses, reproducing 11/11 A49 failures (5/5 original order and 6/6 reversed). Restoring static inhibition on A49 inputs rescued 9/11 (4/5 and 5/6). Both tests passed. Seed 639001 still missed the pause in both orders. Cue-only depression retained the same 148 strong walking windows and preserved all 16 pauses, but required externally supplied timing. None of the depressed conditions restored the required forward activity. Steering was recorded from each source history and held fixed during each replay. No physical fly movement was simulated.

### Verification and decision

All 16 additional recordings matched A49. All 64 reference DNg100 spike trains matched exactly. All 96 replays completed. Four tests passed across paired_checks.py, cue_checks.py and depression_checks.py. In the [recovery environment](recovery.md), run paired_trace.py for seeds 639001–639008 then paired_report.py. A48 and A49 archives are required.

Keep the reference unchanged. A useful next question is whether local activity can distinguish the strong cue from the later pause without a clock or stimulus label. No follow-up was run.

[All replays](phase2-a50-runs.csv) · [Paired differences](phase2-a50-effects.csv) · [Criteria](phase2-a50-gates.csv)
