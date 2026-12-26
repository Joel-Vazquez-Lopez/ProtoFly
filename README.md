# ProtoFly

**From connectome to communication.**

ProtoFly explores whether populations of connectome-constrained digital
*Drosophila* can develop structured communication through non-linguistic
interaction alone.

## Core question

Can communication emerge in artificial agents whose neural architecture is
constrained by the biological connectome of the fruit fly, without providing
predefined words, symbols, syntax, or linguistic representations?

## Principle

ProtoFly begins with **no language**.

The agents are not given:

- words or tokens
- semantic labels
- predefined signals
- grammar
- language-specific objectives

Any communicative convention must emerge through interaction, learning, and
the need to coordinate behaviour.

## Roadmap

1. Reconstruct a connectome-constrained digital Drosophila.
2. Validate neural and sensory dynamics.
3. Introduce biologically plausible learning.
4. Validate learning in a single digital fly.
5. Create a population of five independently learning flies.
6. Introduce tasks requiring information transfer.
7. Measure the emergence of shared signalling conventions.
8. Test compositionality, productivity, and other language-like properties.
9. Identify the neural mechanisms and architectural limits underlying these transitions.

## Status

Phase 0 (a connectome-constrained digital fly, validated as far as the data allow) is closed out, a NeuroMechFly body
works, and the project is at **step 3, learning, which is blocked**. Details and numbers are in
[docs/roadmap.md](docs/roadmap.md).

What works:

- A whole-brain leaky integrate-and-fire model built from the FlyWire connectome (Brian2).
- A body (NeuroMechFly, flygym 2.1.1) with a gait trained here. With a documented diagnostic lesion the brain steers
  the body towards an odour source, and 8 of 10 flies reach a food patch, stop on it and feed
  ([docs/embodiment.md](docs/embodiment.md)).

What does not work yet:

- Odour-reward learning. The plain mushroom-body plasticity rule is not odour-specific, and a hand-set odour-specific
  lesion does not change steering or walking ([docs/learning.md](docs/learning.md)).

Every experiment has its plan and pass criteria written before it runs, failures are reported as failures, and
anything set by hand is labelled as such in the result that uses it.

## Repository layout

| Path | Contents |
|---|---|
| `src/protofly/` | Library: connectome loading and network building, LIF neurons, sensory and environment modules, body and gait code |
| `experiments/` | Numbered experiment scripts, grouped by phase. Each script's header states its question and how to run it |
| `docs/` | Research question, roadmap, and the write-up of each phase, with all results tables |
| `docs/archive/` | Early raw result files (experiments 22-24) |
| `tests/` | Unit tests for the pure modules (`PYTHONPATH=src pytest`) |

## Running experiments

The data are not in this repository. Experiments expect, relative to the repository root:

- `data/raw/flywire/neurons.csv.gz` and `data/raw/flywire/connections_princeton.csv.gz` (FlyWire connectivity),
- `../flywire_annotations/supplemental_files/Supplemental_file1_neuron_annotations.tsv` (FlyWire annotations).

Brain-only experiments run in a Python 3.11+ environment with `pip install -e .`. Body experiments additionally need
flygym 2.1.1 (the scripts were run in a separate environment). Each script is run from the repository root, for example:

    PYTHONPATH=src python experiments/05_learning/49_mb_learning.py

Raw per-run outputs go to `results/`, which is git-ignored; the tables that matter are in `docs/`.

## Licence

See [LICENSE](LICENSE).
