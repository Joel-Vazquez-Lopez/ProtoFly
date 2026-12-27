# 49zzaw · Can releasing negative inputs permit sugar-selective firing?

## Plan before contact recording or intervention

Replay the 16 matched 49zzau contacts. Keep all original inputs in the physical simulations. Save each arrival over the last 200 ms of approach and 1000 ms of contact. Verify original sniff counts, path, scores to 1e-7, choice, contact and MN9 counts, pre-contact and contact voltage, and exact early and late whole-brain contact spike counts. Reconstruct v and g for each of the six primary silent 49zzav cells, with verified linear dynamics and the 1e-6 mV error limit. Exclude a cell on any non-silent or refractory interval or reconstruction failure.

At fixed recorded presynaptic events and identical starting state, remove only incoming negative events from the right MBON09 pair …946 and …847 at right CB0114. Separately test an upper bound removing all negative events at each of the six cells. Keep all positive inputs. Compute only up to the first strict crossing of −45 mV for any inference about spikes. Count a sugar-selective success if the first crossing is during the 1000 ms sugar window and no crossing occurs before contact or anywhere on the matched empty trial. Require ≥7/8 successes and at least 3/4 per initial reward for a qualifying cell. Report closest gaps when silent. This is a fixed-input counterfactual, with no reset or network feedback after a crossing. It cannot establish a behavioural benefit. If no cell passes even the upper bound, investigate missing positive recruitment and timing before considering any intervention in the circuit.

## Results

The 16 simulated approaches and contacts reproduced. All six primary cells qualified across 96 windows. Maximum reconstruction error was below 2 × 10⁻¹³ mV. Removing the two right MBON09 inputs to right CB0114 yielded no crossing. Its closest peak was still 6.669 mV below threshold. Even removing every negative arrival left a 4.149 mV gap there.

| All negative arrivals removed | Sugar crossings | Empty crossings | Selective successes |
|---|---:|---:|---:|
| Right CB0272 | 0 | 0 | 0/8 |
| Right CB0114 | 0 | 0 | 0/8 |
| Left CB0032 | 0 | 0 | 0/8 |
| Left CB0114 | 8 | 0 | 8/8 |
| Right CB0032 | 2 | 0 | 2/8 |
| Left CB0631 | 8 | 7 | 1/8 |

Only left CB0114 passed, with 4/4 per initial reward. Four CB0631 pairs already crossed before taste. Crossing counts include these early failures. Removing all negative arrivals is a mathematical upper bound with positive arrivals held fixed. This does not describe the unmodified circuit. [Recurrent check](49zzax-recurrent.md).

[Starting states](49zzaw-states.csv) · [Arrival sums](49zzaw-events.npz) · [First crossings](49zzaw-crossings.csv) · [Summary](49zzaw-summary.csv). The three event channels are positive, negative from the two right MBON09s, and other negative. Time zero denotes contact. Use the [49zzah worker commands](49zzah-reward.md) with `--release-probe` instead of `--reward-probe`, then `.venv/bin/python experiments/05_learning/49zzaw_release.py`.
