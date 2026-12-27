# 49zza · Live modulation of existing KC to MBON connections

## Plan before live simulation

Repeat the 49zx two-sequence task with new paired seeds 492101–112, preserving episode 5 omission and reversals at episodes 8 and 9. Use the same physical controller and taste assay. Replace the added receptor accumulator with modulation of the 15,535 existing 49z KC to target MBON connections. Use 49zy inferred-side calibration, estimated without reward labels. Carry only the signed KC trace across resets. Use the 49zz scaling exactly and verify each weight against the live Brian2 array. Leave every other connection unchanged. Weights remain in force across sensing, movement and taste.

During each odour sample count actual presynaptic KC spikes over the last 900 ms. Score the fraction of unmodified target drive lost using the actual live weights and the same spikes under reference weights. Do not feed assignment, true side, sugar, odour identity or goal coordinates to the scorer. Ties favour first. Update the signed trace from the centred KC contrast and actual MN9 response only after contact. Side calibration is for the update, not for the fractional score. Log actual pooled target spikes and how often the lower spike count alone would have selected the rewarded odour. Use it as a diagnostic only. This experiment measures an engineered weight-sensitive reader. It does not show that native MBON rates steer the fly or that a network without the reference can read the learned changes.

Apply the same behavioural and taste gates as 49zx. Recompute the zero-carryover comparison on the same recorded observations with the last eligible signed contrast only. Require wrong choices at episode 6 in both zero-carryover controls. Record the no-update decision control. Verify all applied scales in [0.2, 1], no weight change on the first observation, exact reconstruction to 1e-7 and compare observed KC activity across paired histories. Do not assume it stays identical in a recurrent circuit. No post hoc changes. Report the result and all failed gates before expanding the experiment.

## Reproduction

Prepare the 49zy centring arrays and 49zz reference strengths first. Use the same live simulation environment and inputs as 49zv. The 49zy mean arrays were computed using separate seeds 490101–106. The 49zza arms use 492101–112. Each episode begins by restoring the same network and body state. The signed KC trace remains external. The simulation applies the learned scales to the existing synapses before either odour is sampled. Only the aggregate drive calculation receives the counterfactual reference, never a second independent neural simulation.

```sh
D=experiments/05_learning
.venv/bin/python "$D/49zy_kc.py" prepare
.venv/bin/python "$D/49zz_drive.py" prepare
for block in 0 1; do
  PYTHONPATH=src .venv-body/bin/python "$D/49zv_taste.py" --block "$block" --kc
done
.venv/bin/python "$D/49zza_report.py"
.venv/bin/python "$D/49zx_plot.py" --kc
```

The [compact replay](49zza-replay.npz) contains counts by sequence, episode, presentation and KC, perceived side per presentation, the two calibration means and the unmodified positive outgoing contact total per KC. For each sample the score is the sum of count × strength × fractional depression divided by the sum of count × strength. Common scale factors cancel. This is a linear count-based drive proxy. It ignores spike timing, postsynaptic refractoriness and coincident inhibition. The separate MBON comparison uses the lower of the two measured summed output spike counts with ties going to the first channel.

## Results · 27 December 2026

**The live pilot passed the engineering criteria.** Both sequences started with zero modified weights. Subsequent episodes weakened between 409 and 818 of the 15,535 mapped connections. The independently reconstructed scores differed from the live values by at most 2.64 × 10⁻¹⁶. All 48 sensory sides were inferred correctly. The paired KC count vectors differed in 22/24 comparisons across the two histories. Reusing the same neural draws does not keep a recurrent network's later responses fixed.

| Test | Result |
|---|---|
| Initial acquisition, episodes 2–4 | 6/6 intended contacts |
| Episode 5 without sugar | 2/2 intended contacts |
| Episode 6 with sugar restored | 2/2 intended contacts, 0/2 correct zero-carryover choices |
| First correct contact after a switch | Episode 9 for the episode 8 switch and episode 11 for the episode 9 switch |
| Late reversal from switch + 2 | 5/5 intended contacts, 5/5 zero-carryover choices and 2/5 no-update choices |
| Taste classification | 23/24 correct |
| Minimum upright score | 0.905 |

![Which patch the fly reached and how it responded to taste](49zza-taste.png)

In the first sequence the episode 6 sugar contact produced only 21 spikes against the threshold of 30. The fly then switched prematurely on episode 7. After encountering the wrong patch it returned to the old preference just as the real switch occurred. In the second sequence, two consecutive unrewarded contacts followed the real switch before the fly changed preference. The timing of both histories matters. All 24 episodes ended in a contact. Across them, 19 reached the intended odour, including the two deliberately empty patches. This means 17 contacts delivered sugar.

The [episode records](49zza-results.csv) and [trajectory traces](49zza-traces.csv) include failures. The lower actual MBON spike count would have identified the intended odour in 17/24 comparisons without ties. That is a diagnostic on the same observations. It does not show how an alternative policy would move or what it would learn. Neither this calculation nor the 19/24 live result establishes native readout. The model still receives a baseline reference, an external signed update, separate odour observations, hand-set taste threshold and receptor steering. The immediate control benefit is resisting an omission. The late reversal results show no advantage over the one-step decision control.
