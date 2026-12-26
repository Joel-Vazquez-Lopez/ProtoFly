# Roadmap and status

Last updated 26 December 2026.

| # | Step | Status |
|---|---|---|
| 1 | Reconstruct a connectome-constrained digital *Drosophila* | Done (Phase 0). FlyWire-based whole-brain LIF model. |
| 2 | Validate neural and sensory dynamics | Mostly done; limits documented in [biological_fidelity.md](biological_fidelity.md) and [dynamics_fidelity.md](dynamics_fidelity.md). In this model any odour recruits DNge054 and silences the walking command DNg100; a diagnostic lesion is used to work around it ([phase0_closeout.md](phase0_closeout.md)). |
| - | Body (NeuroMechFly, flygym 2.1.1) | Working ([embodiment.md](embodiment.md)): own trained gait; with the lesion the brain steers the body towards odour; 8 of 10 runs reach food, with increased MN9 activity on the patch. |
| 3 | Biologically plausible learning | **Blocked** ([learning.md](learning.md), experiments 47-49h). See below. |
| 4 | Validate learning in a single digital fly | Not started (needs 3). |
| 5-9 | Five learning flies, information transfer, shared signalling, language-like properties, mechanisms | Not started. |

## Where step 3 stands

- The plain mushroom-body rule (dopamine-paired depression of the KC to MBON synapses of the Kenyon cells active
  during reward) lowers the response to the trained and the untrained odour alike (experiments 49, 49d, 49e).
- At the model's own synaptic strengths the MBONs hardly depend on Kenyon-cell input; they respond only after the
  KC to MBON weights are scaled by hand (49b, 49c).
- A hand-set lesion of the Kenyon cells specific to the trained odour gives an odour-specific MBON drop of about 32%,
  which replicates on new trial seeds (49f, 49g). It needs knowledge of the other odour's response, so it is a
  diagnostic, not a learning rule.
- That MBON change does not reach the steering (DNa02) or walking (DNg100) neurons (49h), so a closed-loop choice
  test with the body (experiment 50) is not run.

[Experiment 49i](49i-paths.md) found short routes to all four descending neurons. [49j](49j-activity.md) found that MBON07 accounted for 48% of the net loss. Neither side passed the descending response criterion. [49k](49k-inputs.md) found a larger proportional loss on the left despite the higher right baseline.

Next, check whether the left-minus-right steering change holds on fresh seeds with the same diagnostic deletion. A learning rule that can distinguish odours using reward alone remains open. Experiment 50 stays gated on learning.
