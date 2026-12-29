# What does a fly do in an empty arena?

**From rest it stays silent. After five seconds of artificial walking drive, it keeps moving in tight left circles.** This is the starting point for studying spontaneous behaviour alongside the [learning experiments](learning.md).

![Recorded paths, spikes per second and steering controls](phase2-arena.png)

Each path starts at the origin. The panels use the same distance scale. The lower plots show both seeds, which overlap closely. The resting fly moved less than 0.005 mm as the body settled.

| Test | What happened |
|---|---|
| [A01 · Rest and sustained drive](phase2-a01.md) | No spikes from rest. Continuous drive produced 20 left turns in a minute. |
| [A02 · Withdrawal](phase2-a02.md) | Both flies stayed active through the remaining 55 seconds. Walking commands occupied 50.80 and 50.45 seconds. |
| [A03 · Body controls](phase2-a03.md) | Reversing steering reversed the turns. Zero steering left a smaller right drift. |
| [A04 · Steering inputs](phase2-a04.md) | Left DNa02 received stronger net input. No individual type explained half the gap. |
| [A05 · Wiring and firing](phase2-a05.md) | Differences in weighted firing accounted for about 82% of the direct input gap on both withdrawal histories. |

Four continuous brain and body runs used the same intact, unscaled model. Two withdrawal seeds sampled the same wiring. Six additional body replays reused the commands. The gait, walking gate, turn decoder and starting drive are engineered. There was no sensory feedback from the body, odour, food or reward. The experiments establish persistence over the observed interval. Spontaneous starts, varied exploration, appropriate pauses and responsiveness to new cues remain open.

## Reproduce the checks

From the repository root with NumPy, pandas and pytest installed, audit the saved measurements without simulating a fly.

```sh
python -m pytest -q experiments/06_autonomy/arena_checks.py
```

The phase2 CSV files record 50 ms windows after an initial pose at time zero. Corresponding NPZ files hold full-minute counts indexed by sorted neuron ID, motor and BPN indices, timestep and seed. The A03 archive stores time, filtered turn, x, y, z, yaw and upright alignment in that order. A04 uses a positive sign for model excitation and a negative sign for inhibition.

## Regenerate the measurements

Use the [local setup](../README.md#run-locally), local FlyWire tables, the trained 42c gait and the supplemental neuron annotation table referenced in steering_inputs.py. The body environment also needs Brian2. These commands rewrite experiment outputs. The plotting step requires Matplotlib.

```sh
export PYTHONPATH=src
p=experiments/06_autonomy
mkdir -p results
for mode in off on withdraw repeat; do
  .venv-body/bin/python "$p/empty_arena.py" "$mode"
done
.venv/bin/python "$p/arena_report.py" off on
.venv/bin/python "$p/withdrawal_report.py"
for mode in withdraw repeat; do
  .venv-body/bin/python "$p/steering.py" "$mode"
done
.venv/bin/python "$p/steering.py" score
.venv/bin/python "$p/steering_inputs.py" --collect
.venv/bin/python "$p/input_balance.py"
MPLBACKEND=Agg .venv/bin/python "$p/arena_figure.py"
```
