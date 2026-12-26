# ![ProtoFly — From connectome to communication](docs/protofly.svg)

**Can digital fruit flies invent signals together?** ProtoFly starts with the wiring of a fruit fly brain. The long-term test is whether five flies can learn to coordinate without a shared vocabulary, predefined signals or a language-specific objective.

[Research question](docs/research_question.md) · [Roadmap](docs/roadmap.md) · [Experiment log](docs/learning.md) · [Run locally](#run-locally)

## What one fly can do

**8 of 10 runs reached food.** In eight-second trials, the simulated fly found the patch in all five runs with the source on the left and three of five with it on the right. Seven stayed after arrival. One left and returned. Activity in the feeding neuron MN9 rose three- to sixfold on food.

| Stage | What the experiments show |
| :--- | :--- |
| [Brain](docs/phase0_closeout.md) | A Brian2 model uses FlyWire connectivity and leaky integrate-and-fire neurons. In the intact model, odour suppresses walking. |
| [Body](docs/embodiment.md) | With four DNge054 → DNg100 connections disabled, the brain steers a NeuroMechFly body using a gait trained in simulation. Experiment 46d used hand-set drive `min(1, DNg100 spikes / 8)` and turn gain `0.4`. |
| [Learning](docs/learning.md) | **Blocked at step 3 of 9.** The learning rule also weakened the response to the unrewarded odour. The two-source choice test and group experiments remain unrun. |

### Where the learning signal stops

Experiment 49h measured responses to the same odour before and after a hand-set change to mushroom body inputs. The criterion for a downstream effect required at least a 20% change in steering or walking neuron activity.

| Response to the rewarded odour | Before → after, mean spikes | Change |
| :--- | ---: | ---: |
| Target mushroom body output neurons (MBONs) | 314 → 215 | **−32%** |
| Steering (DNa02, both sides) | 125 → 128 | +3% |
| Walking (DNg100, both sides) | 2.3 → 2.3 | 0% |

The experimenters multiplied Kenyon cell → MBON weights by five and then set selected weights to zero. Selecting those cells required knowing the responses to **both** odours. Earlier learning trials applied reward directly and used hand-set depression factors. [Experiments 47–49h](docs/learning.md) explain why these results fall short of learned behaviour.

[Tracing the wiring](docs/49i-paths.md) showed that 28 of 30 target MBONs have paths to all four steering and walking neurons in the model. The [cell-by-cell replay](docs/49j-activity.md) traced **48% of the net spike loss to four MBON07 cells**. Left steering activity fell 6.2% and right activity rose 9.4%. Neither cleared the threshold. [The input audit](docs/49k-inputs.md) explains why the side with more lost spikes had the smaller proportional drop.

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
