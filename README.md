# ![ProtoFly — From connectome to communication](docs/protofly.svg)

**Can digital fruit flies invent signals together?** ProtoFly starts with the wiring of a fruit fly brain. The long-term test is whether five flies can learn to coordinate without a shared vocabulary, predefined signals or a language-specific objective.

[Research question](docs/research_question.md) · [Roadmap](docs/roadmap.md) · [Experiment log](docs/learning.md) · [Run locally](#run-locally)

## What one fly can do

**8 of 10 runs reached food.** In eight-second trials, the simulated fly found the patch in all five runs with the source on the left and three of five with it on the right. Seven stayed after arrival. One left and returned. Activity in the feeding neuron MN9 rose three- to sixfold on food.

| Stage | What the experiments show |
| :--- | :--- |
| [Brain](docs/phase0_closeout.md) | A Brian2 model uses FlyWire connectivity and leaky integrate-and-fire neurons. In the intact model, odour suppresses walking. |
| [Body](docs/embodiment.md) | With four DNge054 → DNg100 connections disabled, the brain steers a NeuroMechFly body using a gait trained in simulation. Experiment 46d used hand-set drive `min(1, DNg100 spikes / 8)` and turn gain `0.4`. |
| [Learning](docs/learning.md) | **Step 3 of 9 remains open.** Changing which odour earned reward changed the mushroom body response. The two-source learned choice test and group experiments remain unrun. |

### Steering with two distinct odours

**46 of 48 body replays turned toward the stimulated side.** Each odour combined its own sensory channel with a shared component. The first run missed two left turns for DM4. On [fresh seeds](docs/49w-repeat.md), all 24 turns were correct. The brain received fixed sensory input for each trial, then a simulated body replayed the recorded commands for 0.9 seconds. These trials test steering without live sensory feedback or learned preference.

![Body trajectories for both odours in the initial and repeated tests](docs/49w-trajectories.png)

### Testing odour memory

An early hand-set deletion reduced the target mushroom body output by 32%. Its apparent steering effect [failed to replicate](docs/49l-fresh.md) on 12 new seed pairs. Later tests supplied a reward bit directly and updated weights using each Kenyon cell’s own activity. The model still needs a working route from sugar sensing to reward.

In [49n](docs/49n-network.md), the response fell more for the rewarded odour in all six paired comparisons for each assignment. The reductions of 29.62% and 27.12% both missed the 30% criterion. [The matched comparison](docs/49q-attribution.md) shows that the earlier deletion missed the same criterion on these seeds.

[49x](docs/49x-expression.md) tested a spike-count rule in the movement setup. Rewarding DM1 reduced its response by **21.50%** and the other odour by **12.39%**. Rewarding DM4 reduced its response by **19.69%** and the other odour by **4.36%**. Neither assignment passed. [Shared Kenyon cells](docs/49y-overlap.md) accounted for more than 98% of the direct input loss for the unrewarded odour. [Read the experiment sequence](docs/learning.md) for the controls, settings and trial tables.

## Run locally

The [unit tests](tests/) need only Python 3.11+ and pytest. From the repository root, run

```sh
PYTHONPATH=src python -m pytest -q
```

For brain experiments, supply the following files separately. Paths are relative to the repository root.

```text
data/raw/flywire/neurons.csv.gz
data/raw/flywire/connections_princeton.csv.gz
../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv
```

To reproduce the first learning test in a Python environment, run

```sh
python -m pip install -e .
PYTHONPATH=src python experiments/05_learning/49_mb_learning.py
```

Body experiments also require FlyGym 2.1.1. We used a separate environment for them.

## Explore the project

- [Model code](src/protofly/) covers the connectome, neurons, sensors, environment and body.
- [Experiment scripts](experiments/) are numbered by phase. Match the number to the [research notes](docs/) for the plan, pass criteria, hand-set parameters and results.
- [Archived outputs](docs/archive/) cover experiments 22–24. Current raw logs stay local in `results/`.

The [licence file](LICENSE) is currently empty.
