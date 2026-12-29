# Steering balance and walking recovery

**An optional motor correction reduced net circling by 84–86% on two one-minute body replays.** It preserved at least 95% of strong left–right odour contrast in separate held-out command tests with the gait adjustment. Weak steering and continued walking remain unreliable. The model still needs stimulation to leave rest.

![Measured empty-air paths and held-out strong odour commands](phase2-balance.png)

## What keeps the fly turning left?

The onset and the persistence have different evidence. [A14](phase2-a14.md) traced an early unequal input to DNg75. Here we interrupted connections after the steering bias had already developed. These tests implicate several pathways. No one pathway met the correction criteria.

| Test | Result |
|---|---|
| [A15](phase2-a15.md) | Direct CB0564 input to DNa02 contributed on both seeds. Removing its direct and DNg75 routes together reduced commands by only 20–22%. |
| [A16](phase2-a16.md) | Five of the six persistent inputs also reversed with odour. LAL051 was the exception. |
| [A17](phase2-a17.md) | Removing 39 internal connections still left strong turning. Inhibitory edges helped suppress right DNg75. |
| [A18](phase2-a18.md) | PS019 supplied a shared external bias to DNg75, CB0564 and DNa06. |
| [A19](phase2-a19.md) | Removing PS019 inputs to the group and internal inhibition reduced the neural gap by 48–54% but the clipped command by only 28–31%. |

## A reversible correction

The [optional decoder](../src/protofly/agents/steering_calibration.py) estimates the persistent component of steering from its own recent command. Pooled antennal spikes lower that compensation during sensory activity. The decoder sees no source coordinates, reward, trial clock or odour side. Mirroring DNa02 counts reverses its output. It does not repair asymmetric firing inside the brain. The trained body also needs a small positive trim for its intrinsic right drift.

| Test | Result |
|---|---|
| [A20](phase2-a20.md) and [A21](phase2-a21.md) | Initial calibration reduced command bias, but one physical trajectory missed the 80% rotation reduction threshold. |
| [A22](phase2-a22.md) and [A23](phase2-a23.md) | Fresh cue transitions exposed slow recovery. A gait trim estimated from the other history improved both empty-air paths. |
| [A24](phase2-a24.md) | Faster command feedback passed the primary development checks. A short gap and one weak direction remained problematic. |
| [A25](phase2-a25.md) | On two unseen histories the frozen decoder retained over 99.9% of strong contrast before gait trim. One weak right signal was already wrong upstream. |
| [A26](phase2-a26.md) | With trim, original net rotations of +18.35 and +18.14 became −2.84 and −2.58. Absolute turning also fell about 45%. Both paths still looped. Strong contrast retained 95.1–97.8%. |
| [A27](phase2-a27.md) | Removing sensory modulation reduced strong contrast by 81% and 32%. The prespecified 50% effect on both histories failed. |

For opt-in experiments instantiate one FeedbackCalibration per fly. Pass left and right DNa02 counts plus emitted Orco-like population spikes divided by the number of cells every 50 ms. Keep that state across odour changes. The A26 cross-history actuator trim is applied separately, only during walking and before the existing filter. The production default and earlier learning benchmarks are unchanged.

## Why steering alone is insufficient

The intact walking gate was active in just two of 40 strong-odour windows on the held-out histories. The following tests progressively isolate the walking pair. Only their intact controls represent the original fly.

| Test | Result |
|---|---|
| [A28](phase2-a28.md) | DNge054 was still active after odour ended. Removing its direct arrivals alone did not restore enough walking. |
| [A29](phase2-a29.md) | The largest missing excitatory inputs were reciprocal DNg100 spikes and DNbe003. Replaying a cell’s past output can make recovery look easier. |
| [A30](phase2-a30.md) | Simulating reciprocal feedback directly reproduced all intact ticks. Combined intervention passed, but one history was walking already. |
| [A31](phase2-a31.md) | Both stopped histories restarted within 100 ms when DNbe003 excitation was replayed and DNge054 input suppressed. Neither intervention alone passed. |

The next experiment should trace why DNge054 stays active and DNbe003 loses drive after odour offset, then test recovery in the full circuit without injecting historical spikes. No autonomous restart, odour approach or biological validation is claimed here.

## Reproduction

Use the [autonomy setup](autonomy.md) and the A02, A03, A06, A09 and A10 records. The public evidence checks need NumPy, pandas and pytest. Full regeneration also needs the local raw tables, A06 full spike histories, brain and body environments, and trained gait. Commands below rewrite outputs.

```sh
export PYTHONPATH=src OPENBLAS_NUM_THREADS=1
p=experiments/06_autonomy
py=.venv/bin/python
"$py" -m pytest -q "$p/balance_checks.py"
for seed in 620601 620602; do "$py" "$p/late_routes.py" "$seed"; done
"$py" "$p/late_routes.py" score
"$py" "$p/persistence.py" --collect
for seed in 620601 620602; do "$py" "$p/internal.py" "$seed"; done
"$py" "$p/internal.py" score
"$py" "$p/external.py" --collect
for seed in 620601 620602; do "$py" "$p/common.py" "$seed"; done
"$py" "$p/common.py" score
"$py" "$p/calibrate.py"
for seed in 622001 622002 625001 625002; do "$py" "$p/fresh.py" "$seed"; done
"$py" "$p/fresh.py" score
"$py" "$p/feedback.py"
"$py" "$p/validation.py"
for module in physical trim final_body; do
  for name in withdraw repeat; do .venv-body/bin/python "$p/$module.py" "$name"; done
  "$py" "$p/$module.py" score
done
"$py" "$p/forward_trace.py" a27
for seed in 625001 625002; do "$py" "$p/fresh.py" "$seed" --trace; done
"$py" "$p/forward_trace.py" a28
"$py" "$p/restore.py" --collect
"$py" "$p/closed_pair.py"
"$py" "$p/closed_pair.py" --late
MPLBACKEND=Agg "$py" "$p/balance_figure.py"
```

In neural archives t is a 0.1 ms tick. Physical arrays follow the A03 column order. Air ratios compare absolute signed sums, so opposing turns can cancel. Absolute turns and XY paths are reported independently. A22/A25 gap and weak rows are descriptive. A27’s passed column reuses the A22 direction and air checks for the unmodulated control. The separate A27 contrast criterion is evaluated in the report.
