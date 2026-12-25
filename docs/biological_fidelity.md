# Biological Fidelity: What the Phase 0 Model Does and Does Not Reproduce

Drafted 25 Dec 2026 from the experiments recorded in `docs/phase0_closeout.md` (experiments 32-41) and the
earlier experiment results in this repository. Neural dynamics are documented in `docs/dynamics_fidelity.md`.
Every statement below points to an experiment; nothing here is a claim about flies unless a source is named.

## Reproduced

| Behaviour | Evidence | Note |
|---|---|---|
| Sugar input drives the feeding motor neuron MN9 | exp. 32, condition A: MN9 127.9 Hz at 100 Hz input | Shiu et al. report 67.0 Hz; the gap is partly unexplained |
| BPN input drives the walking command DNg100 | exp. 35: about 84 spikes/s per side, no odour | holds under substrates A and C |

## Not reproduced (known model limits)

| Expected in flies | In the model | Evidence |
|---|---|---|
| Flies keep walking, and walk upwind, in attractive odours | Any odour input tested (all Orco ORNs from 2 Hz; one glomerulus of 38 ORNs at 100 Hz) recruits the DNge054 pair and silences DNg100 | exp. 35-37, 39 |
| Odour responses end when the odour ends | Odour-driven activity outlasts a 300 ms pulse by at least 700 ms; walking does not return | exp. 41 |
| Glomerulus identity shapes behaviour | An apparent DA2/VM2 exception vanished when unlabelled neurons were given labels | exp. 37 (A vs C) |

Fixes tested that do **not** restore walking in odour: spike-frequency adaptation (olfactory or all neurons,
exp. 38), lower odour rates (exp. 39), and scaling cholinergic antennal-lobe local neurons by 0.15 as in
Minnick et al. 2026, arXiv 2610.33881 (exp. 41). Lesions that do restore it, reported as diagnostics only:
DNge054's four connections onto DNg100 (exp. 34), or the outputs of AL-AST1, SAD040, PLP096 and DNb05 together
(exp. 40).

## Substrate caveats

- 19,658 neurons (14%) have no transmitter label in `neurons.csv` and are silent by default (condition A),
  removing 3,725,271 synapses. Condition C fills them from Schlegel et al.'s `top_nt`; conclusions above are kept
  only if they hold under both (exp. 32-33, 37).
- Glutamate is treated as inhibitory, as in Shiu et al. Making it excitatory everywhere makes the brain run away
  (15,700 neurons active without input, exp. 40), so it is not a usable alternative as a global switch.
- DNge054's GABA label is low-confidence (0.56 / 0.63); its second choice, glutamate, is also inhibitory here.
- The model has no gap junctions, neuromodulation, spontaneous activity or nerve cord (see Shiu et al. 2024 and
  Minnick et al. 2026 for the same limits).

## Consequence for later phases

Behaviours that depend on odour-guided walking cannot be studied with the brain-only model and the current
hand-set motor readout without an explicit, reported lesion. The documented route used elsewhere is a nerve cord
plus a physics body (BANC + NeuroMechFly, Minnick et al. 2026); adopting it is a Phase 0 decision still open.
