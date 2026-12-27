# 49zzh · Fresh paired transfer of the spike-only controller

## Conditional plan before simulation

Run only if 49zzf passes its locked criteria. Freeze the 4× trace multiplier, original 49zzb coefficients, taste threshold, walking, sampling order, source layouts, omission and switch schedule. Replace the paired seeds with 492301–492312. Run both learning histories and the matched physical no-update controls. Use the complete [49zzc gates](49zzc-live.md), including exact first observations, score replay, ≥22/24 taste, ≥5/6 acquisition, both omissions and returns, recovery in both by switch + 2, ≥4/5 late, minimum upright ≥0.8 and ≥25 percentage points over no updates in the combined window. Also require ≥10/11 intended window contacts to reproduce the absolute 49zzf performance threshold. The paired comparison to a standard-gain run was specific to 49zzf. Do not compare across seed cohorts as if matched.

Report every episode and any misses separately for each direction. This tests neural draws only. Layout, order and timing remain confounded with episode. If it fails, do not claim generalisation or adjust thresholds. If 49zzf itself fails, leave this protocol unrun.

## Reproduction

The 49zzf paired run passed, activating this plan. Keep the 49zzb model from the original screen. The two control blocks partition the twelve seeds. The [counts](49zzh-counts.csv), [episode outcomes](49zzh-results.csv), [control records](49zzh-control.csv) and [trajectories](49zzh-traces.csv) follow the 49zzc conventions.

```sh
export PYTHONPATH=src MPLCONFIGDIR=/private/tmp/pfly26
D=experiments/05_learning
for block in 0 1; do
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --spikes --strong --fresh
  nice -n 8 .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --spikes --control --fresh
done
.venv/bin/python "$D/49zzc_report.py" --fresh
.venv/bin/python "$D/49zzf_plot.py"
.venv/bin/python "$D/49zzi_sparse.py"
.venv/bin/python "$D/49zzj_residual.py"
```

## Results

**The original result did not replicate.** The fly reached the intended patch on 8/11 acquisition and late trials against 6/11 without updates. The difference of 18.2 percentage points missed the 25-point criterion, and 8 fell short of the required 10. Early acquisition was 4/6. Both histories reached the intended patch during the omission but neither returned the next episode. Late reversal passed at 4/5. Both reached the new target by switch + 2. First observations matched exactly, score reconstruction passed and the minimum upright score was 0.909.

![The first and fresh cohorts compared with their own no-update paths](49zzh-contacts.png)

The body reached the chosen patch in every learning episode. The DM1-first schedule missed episodes 1, 2, 3 and 6. It selected the new patch at episode 8 before observing the change. The DM4-first schedule missed 6, 9, 10 and 12. It reached the new patch at 11 but registered only 25 MN9 spikes. This was the sole taste error (23/24). Overall there were 16/24 intended contacts, 14 sugar deliveries and 13/24 intended control contacts. Total and ratio scores each identified 17/24 on the learning observations.

The [reduced readers](49zzi-sparse.md), [sensory calibration](49zzj-residual.md) and [taste sensitivity](49zzk-taste.md) are separate offline analyses. They cannot change this result.
