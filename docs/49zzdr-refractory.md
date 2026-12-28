# 49zzdr · Does persistence require zero receptor refractory periods after withdrawal?

## Plan before recording

Repeat the 16 paired-history withdrawal trials of 49zzdq using the same seeds, learned traces, odour approach and LB3c panel selection. At contact, after switching the panel and setting all olfactory and taste rates to zero, restore every zero refractory period on the directly stimulated sensory roots to the network default of 2.2 ms. Verify the entire set of zero settings against the 1,497 stimulated olfactory cells and selected 12 LB3c roots. Verify all cells have the default afterward. Check the original approach, exact final 500 ms spike stream and identical paired contact pose against the previous off arm. Record one second of neural events. Do not change any synaptic weights, pre-contact settings or default simulation behaviour.

Repeat the 49zzdq bin and persistence checks against the same pre-contact baselines. For each of the four leading sources require ≥50% of pre-contact spikes in the final 500 ms in ≥7/8 histories and ≥3/4 per initial reward separately in both cohorts. Report ratios to the previous withdrawal, exact event agreement and olfactory target counts. Call persistence dependent on zero settings only if the previous arm passed and restoration drops below half of that arm in ≥7/8 with ≥3/4 per initial reward in both cohorts. Intermediate outcomes are inconclusive. If activity persists, test a cold start without exogenous drive versus removal of recurrent input to distinguish initiation from maintenance. This protocol tests settings after contact only.

## Correction before recording

Source inspection of 49o_lateral.prepare revealed that 49zzdq also retained a 50 Hz artificial walking drive to BOLT protocerebral neurons (BPNs). These non-sensory cells have zero refractory periods by design. The original requirement that every cell have the default afterward was incompatible with isolating receptor settings. Require the exact union of sensory and BPN zeros initially, then only the BPN set at zero and every other cell at 2.2 ms. Preserve BPN input and settings here. No trial ran before this correction. The separate [49zzds control](49zzds-walking.md) removes walking drive.

## Results

Restoring all 1,509 sensory refractory periods at contact left only the 32 artificially driven walking cells at zero. In 9/16 histories, every recorded spike time and neuron index matched the corresponding 49zzdq withdrawal. Both cohorts passed persistence for all four sources in 8/8 histories each. None fell below half of its original withdrawal count.

| Source | bp restored / original | bs restored / original |
|---|---:|---:|
| Right SMP177 | 514 / 516 | 517 / 507 |
| Left SMP177 | 394 / 394 | 381 / 372 |
| Right CRE011 | 596 / 593 | 589 / 595 |
| Left CRE011 | 340 / 342 | 334 / 325 |
| Total ratio | 99.95% | 101.22% |

The olfactory targets were silent in the final 500 ms. The result addresses settings after withdrawal and does not rule out effects of the earlier sensory drive. Use the 49zzdq commands with `--odour-drive restored`. Score after completing [49zzds](49zzds-walking.md). [Combined controls](49zzds-controls.csv) · [Bins](49zzds-bins.csv) · [Summary](49zzds-summary.csv)
