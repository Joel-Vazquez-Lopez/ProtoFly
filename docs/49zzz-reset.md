# 49zzz · Remove the learned state at the immediate return

## Plan before analysis and probes

The first two histories of 49zzw have reached the fork. Both returned on episode 6. The late branch comparison isolates differences between two reward histories but cannot explain why a particular return fails. Test necessity of the stored trace for the immediate post-omission neural decision by taking **every** episode 6 across the eight histories. Do not select on error or margin. Restore the normal start state and original seed, layout and order. Reproduce both samples at the stored trace first. Require exact whole-brain counts, side estimates, choices and KC and MBON counts and score reproduction to 1e-7. Then set only the external trace to zero (restoring unmodified KC strengths) and repeat the same two sniffs. No walking or taste after these probes.

Measure history-on minus history-off target score advantage, coefficient-weighted contribution of every MBON and count change by side on all frozen routes. Require a positive score shift in ≥6/8 and ≥3/4 per initial reward, plus ≥2 net additional intended decisions to call the stored trace beneficial at return. For every error report whether its unmodified margin was already negative and whether the update shifted it toward the target. For every route stage and odour compare the target's spike change against its expected sign, with exploratory reliability at ≥3/4 strictly positive signed differences and ≥1 mean signed spike. Report each of the leading cells even if this fails. Matched neural seeds do not prevent recurrent trajectories from diverging. This is a causal intervention on the whole stored trace, not on single connections. No causal inference about a relay or physical path.

## Reproduction

After 49zzw, use the same local brain and body environment for the probes. The worker first handles the fresh returns, then the original 49zzp selected cases for [49zzab](49zzab-original.md). Probes stop before walking. Their off decisions are counterfactual choices, not observed physical contacts.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --reset-probe
done
.venv/bin/python "$D/49zzz_reset.py"
.venv/bin/python "$D/49zzab_original.py"
```

[Return comparisons](49zzz-returns.csv) · [Cell contributions](49zzz-cells.csv) · [Route stages](49zzz-paths.csv) · [Reset counts](49zzz-reset.npz)

## Results

All eight recorded returns reproduced exactly in whole-brain counts. Intended choices rose from 6/8 with memory cleared to 7/8 with memory active. Two choices improved and one worsened. Margins improved on only 3/8 (DM1 2/4, DM4 1/4). Both benefit criteria failed. History 3 changed from +0.147 to −0.404. The [omission intervention](49zzae-omission.md) separates this reversal from earlier memory.

Mean spike changes with memory active are shown as target / alternative. Both odours often lost spikes together, limiting the contrast available for choice.

| Right source | DM1 target | DM4 target |
|---|---:|---:|
| MBON07 …363 | −8 / −7.5 | −5 / −8.25 |
| MBON07 …956 | −6.25 / −6.25 | −3.25 / −7.75 |
| MBON02 …340 | −4.75 / −3.5 | −2 / −1.75 |

All three target responses passed the exploratory source test for both odours. Across the 32 routes none passed every stage for DM1 and one did for DM4.
