# Walking after odour withdrawal

**Two fresh simulated brains restarted walking commands within 250 ms of the last cue ending.** Neither untreated control restarted. The corresponding body replays moved again, but neither history passed every test. One missed a walking-duration threshold and the other turned the wrong way for a strong right cue.

![Matched physical restart trajectories](phase2-restart.png)

The experiment used a 500 ms walking stimulus at startup, strong and weak odour pulses in opposite orders, then three seconds of air. The candidate adds continuous spike-frequency adaptation to the model’s 3,395 olfactory, antennal lobe projection and local neurons. Each spike adds 0.25 mV to a subtractive drive that decays with a one-second time constant. These are experimental parameters. No connections were removed, no state was reset at odour offset and no stored spike train or new drive initiated the restart. The default model is unchanged.

## Why walking stopped

![Unmodified sensory and motor time courses](phase2-recovery.png)

- [A32](phase2-a32.md) measured persistent DNge054 firing despite sensory silence. DNbe003 retained excitation but received much stronger inhibition.
- [A33](phase2-a33.md) found that removing AL-AST1 and PLP096 arrivals together in fixed replay reduced late DNge054 firing by about 63%. Removing DNge054 and CB0543 arrivals restored DNbe003 output. These are isolated diagnostics.
- [A34](phase2-a34.md) tested adaptation directly on the inhibitory cells. Brief recovery did not last.
- [A35](phase2-a35.md) traced PLP096 activity to M_l2PNm16 and much of CB0543 activity to DNbe007. AL-AST1 had more distributed inputs.
- [A36](phase2-a36.md) moved adaptation upstream. The lower gain passed both development histories and was frozen.
- [A37](phase2-a37.md) tested that setting on independent histories against paired controls. Both restarted, but one produced 15 of 20 required final walking windows against a threshold of 16. The other missed the strong right steering sign. Each also missed a weak cue.
- [A38](phase2-a38.md) replayed those spikes through the trained body with the [existing optional calibration](balance.md). Final-second displacement was 14.11 and 19.25 mm with adaptation, versus 0.04 and 0.08 mm without it.

The trajectories use pre-recorded commands and do not provide feedback to the brain. These tests address recovery after a stop. They do not establish spontaneous starts from rest, navigation to a source, biological fidelity or reliable performance across populations.

## Reproduce

From the repository root with the [autonomy setup](autonomy.md), the first command verifies the saved evidence with NumPy, pandas and pytest. Regeneration needs the local model data, annotation table, A25 records and body assets and will rewrite experiment outputs.

```sh
export PYTHONPATH=src OPENBLAS_NUM_THREADS=1
p=experiments/06_autonomy
py=.venv/bin/python
"$py" -m pytest -q "$p/recovery_checks.py"
for seed in 625001 625002; do "$py" "$p/recovery.py" "$seed"; done
"$py" "$p/recovery_report.py"
"$py" "$p/adapt_screen.py" --collect
for seed in 625001 625002; do "$py" "$p/recovery.py" "$seed" --adapt; done
"$py" "$p/above.py" --collect
for seed in 625001 625002; do "$py" "$p/recovery.py" "$seed" --olf; done
"$py" "$p/adapt_report.py" --olf
for seed in 637001 637002; do "$py" "$p/recovery.py" "$seed" --fresh; done
"$py" "$p/restart.py" neural
for seed in 637001 637002; do .venv-body/bin/python "$p/restart.py" "$seed"; done
"$py" "$p/restart.py" body
MPLBACKEND=Agg "$py" "$p/recovery_figure.py"
MPLBACKEND=Agg "$py" "$p/restart_figure.py"
```

Spike ticks are 0.1 ms. The first restart bin counts 50 ms windows from offset, with −1 for no restart. Body archive columns match A03. Candidate output is scored independently of the unmodified references.
