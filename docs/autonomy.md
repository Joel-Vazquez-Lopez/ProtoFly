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

## Where the left turn starts

![DNa02 onset, bias under circuit interventions and odour discrimination](phase2-steering.png)

The six types are DNg75, CB0564, DNae005, DNa11, DNa06 and LAL051. Only their direct connections to DNa02 were disabled in the combined diagnostic. The lower plots show why a smaller resting bias alone is insufficient.

| Test | Result |
|---|---|
| [A06 · Matched pulses](phase2-a06.md) | Matched BPN output still led to left-biased steering. No individual passed the strict onset criterion. |
| [A07 · First spike](phase2-a07.md) | Right DNa02 fired first in both runs. The isolated replay recovered all 2,726 spikes. |
| [A08 · Reversal](phase2-a08.md) | Cumulative left spikes stayed ahead from 78.3 and 55.0 ms. Six input types together explained most of the later bias in replay. |
| [A09 · Recurrent test](phase2-a09.md) | Removing 12 direct inputs left a one-spike post-drive gap in both short simulations. |
| [A10 · Odour](phase2-a10.md) | The same removal weakened odour steering below the preservation criterion on one history. |
| [A11 · Walking pathway](phase2-a11.md) | Disabling four DNge054 inputs at odour onset increased forward firing. Only one trial repeatedly met the walking start threshold often enough. |
| [A12 · Continuous gate](phase2-a12.md) | When already walking, the same four-edge intervention sustained correctly directed commands in all four challenges. |

[A13](phase2-a13.md) traced DNg75 upstream and [A14](phase2-a14.md) verified that all 15 stimulated pairs fired in sync on each seed. The first contributing pair projected 22 vs 0 and 25 vs 23 signed contacts to left vs right DNg75. This explains the earliest input difference on this branch. In fixed-input replay the same source type had no effect on the post-drive spike gap.

These brain-only experiments reused two histories across conditions. No lesion has been adopted. The source of the upstream firing asymmetry remains open. The next priority is to separate sustained walking from restarting during odour exposure while preserving sensory steering.

See [A15–A31](balance.md) for the recurrent interventions, optional motor correction, fresh sensory challenges and walking restart tests.

## Reproduce the checks

From the repository root with NumPy, pandas and pytest installed, audit the saved measurements without simulating a fly.

```sh
PYTHONPATH=src python -m pytest -q experiments/06_autonomy/*_checks.py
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

## Regenerate A06–A14

Use the A04 input table and local brain environment described above. Run from the repository root. A06 saves the full spike records locally in results. The public archives contain the selected events needed for scoring, with 0.1 ms ticks. For A07, A08 and A13, omit the collect option to use the published inputs. Voltage contributions are in mV relative to rest. A09–A11 archives include command neuron events, with sensory events and target IDs for odour trials. An A12 first off bin of −1 means the command never stopped in that interval.

```sh
export PYTHONPATH=src OPENBLAS_NUM_THREADS=1
p=experiments/06_autonomy
py=.venv/bin/python
mkdir -p results
for seed in 620601 620602; do
  "$py" "$p/matched.py" "$seed"
done
"$py" "$p/matched_report.py"
"$py" "$p/arrival.py" --collect
"$py" "$p/reversal.py" --collect
for seed in 620601 620602; do
  "$py" "$p/recurrent.py" "$seed"
  "$py" "$p/recurrent.py" "$seed" --odour
  "$py" "$p/recurrent.py" "$seed" --odour --gate
done
"$py" "$p/recurrent_report.py"
"$py" "$p/odour.py"
"$py" "$p/walk_gate.py"
"$py" "$p/command_replay.py"
"$py" "$p/upstream.py" --collect
"$py" "$p/projection.py"
MPLBACKEND=Agg "$py" "$p/steering_figure.py"
```
