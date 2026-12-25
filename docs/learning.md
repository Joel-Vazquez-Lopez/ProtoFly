# Learning in ProtoFly (Phase 1, started 25 Dec 2026)

Goal: odour-sugar learning in the whole-brain model, then in the body: a fly that learns to approach an odour that
predicted sugar. In flies this is mushroom-body learning: odours activate sparse Kenyon-cell (KC) sets, sugar
activates PAM dopamine neurons, and dopamine changes KC -> MBON synapses.

## Experiment 47 (written before running): are the ingredients present?

See the experiment header for conditions. Ready for plasticity if KC coding is sparse (< 20% of KCs per odour) and
odour-specific (Jaccard < 0.5), and sugar activates PAM (>= 10% active). Minnick et al. 2026 report 67% of KCs
active to every odour in their BANC model, from a self-sustaining projection/local-neuron loop.

## Experiment 47 results (25 Dec 2026)

Fraction of 5,177 KCs active (mean of 3 seeds), Jaccard of KC sets (seed 1), PAM active with sugar:

| substrate | DM1 KCs | DA2 KCs | Jaccard DM1/DA2 | PAM active, sugar |
|---|---:|---:|---:|---:|
| A (default) | 4.9% | 0.0% | n/a (DA2 empty) | 0% |
| C (labels filled) | 29.0% | 33.1% | 0.85 | 0% |
| C + cholinergic ALLN -> ALPN x 0.15 (exp. 47b) | 16.8% | 3.8% | n/a (DA2 empty in seed 1) | 0% |

Criteria not met. Odour coding: sparse only for some odours, dense and overlapping under C, and the Minnick et al.
correction makes it sparser but uneven. Reward: sugar activates no PAM in any substrate. Structurally, excitatory
paths (>= 5 synapses per connection) from the sugar GRNs reach 2 PAM in 2 steps and 100 PAM in 3 steps, so the
pathway exists in the wiring but is too weak in this model to drive PAM.

Consequence: a learning experiment needs a stated reward choice. Candidate (not run): drive PAM DANs directly while
the fly is on sugar, as fly studies do with optogenetic reward; this is a hand-set reward signal and must be
reported as such.

## Experiment 46b result (gate_smooth control, food patch, seeds 1-5)

No body failures (minimum up 0.95 in every run). Source left: 5/5 reached the patch at 1.0-1.05 s, stopped (99% of
windows) and stayed (100%), MN9 per window 2.4-3.9 on vs 0.7-0.9 off. Source right: 0/5 reached it (closest
8.7-13.7 mm): the brain commanded right turns throughout (mean turn -0.34), but the gait's strongest turn
(about 34 deg/s) was too slow to come round. Exp. 42c (running) trains stronger turning.
