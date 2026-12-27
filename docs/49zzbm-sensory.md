# 49zzbm · Dependence on LB4b and coverage of the taste stimulus

## Plan before analysis

At CB0643 use all eight 49zzbh pairs and preserve the initial state, negative arrivals and unselected inputs. Compare intact, omit only LB4b …786, retain only that source among positive arrivals, and omit all positives. Verify additivity to 1e-6 mV. Report late paired mean and peak gains and the 49zzbh signal test for each, and repeat the locked 4× positive sensitivity check. Call a dominant contribution if removing LB4b costs ≥50% of the paired mean voltage gain on ≥7/8 histories with ≥3/4 per initial reward and no nonpositive intact gain. Call it required for the 4× result only if the original passes and removal fails. No inference to native necessity.

Audit all 20 directly stimulated roots by annotated type and side. For the same types count all model cells by side, retaining unknowns and unsigned outputs. Check local code for the source of the list. Flag a coverage asymmetry for a type if one side has zero selected roots and both sides have at least one annotated cell. If present, prioritize a matched sensory control with fixed total input and no synaptic changes. Do not equate annotation alone with demonstrated sugar sensitivity.

## Results

**LB4b dominated the late voltage gain.** Removing its arrivals cost 64.4–73.4% of the paired mean gain in all eight histories. The residual response still passed the voltage test. The 4× diagnostic required the combination of LB4b with other positive arrivals. Neither group alone produced a crossing.

| Positive arrivals | Mean gain (mV) | Peak gain (mV) | Signal | 4× sugar / empty crossings |
|---|---:|---:|---|---:|
| All | 1.253 | 1.923 | Pass | 8 / 0 |
| Omit focal LB4b | 0.400 | 0.915 | Pass | 0 / 0 |
| Focal LB4b only | 0.891 | 1.480 | Pass | 0 / 0 |
| None | 0.038 | 0.818 | Fail | 0 / 0 |

The initial state and negative inputs remain in every replay. All additivity checks passed. There was no crossing at native weights.

The runner reads the list in experiment 32, derived from the [frequency validation](../experiments/00_connectome_validation/validate_sugar_frequency.py). The [phase 0 report](phase0_closeout.md) documents 20 of 21 reference cells in the graph. Every selected root is left. By type, left selected/available and right selected/available were LB3b 2/13 and 0/12, LB3c 9/20 and 0/12, LB3d 5/15 and 0/14, LB4b 4/4 and 0/6. Two selected LB3c cells lacked signed outputs. No type had missing side labels. The local subtype annotations include sugar/low salt, sugar, high salt/heavy metal and putative attractive respectively. The reference stimulus and subtype annotations therefore describe different selections. This cannot identify the correct biological stimulus.

[Windows](49zzbm-windows.csv) · [Summary](49zzbm-summary.csv) · [Coverage](49zzbm-coverage.csv) · [Matched control](49zzbn-balanced.md). Run `.venv/bin/python experiments/05_learning/49zzbm_sensory.py` with 49zzbh, 49j and local annotations.
