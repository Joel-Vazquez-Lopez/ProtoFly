# 49zzcy · Native CB0631 voltage during matched taste contacts

## Plan before recording

Repeat the two 49zzbp sensory conditions on the same eight histories and repeat independently on the eight 49zzbs histories. Monitor left CB0631 (720575940638663221) and left PAM11 (720575940616882757) at the simulation time step through contact. Make no changes to the graph, inputs or spike thresholds. Keep the two cohorts separate. Require the original approach checks, exact late spike counts against the entire matching archive and zero spikes in both target cells in the late window. Report voltage units, sampling phase, threshold and paired early (0–100 ms) and late (100–1000 ms) mean and peak differences.

Primary criterion is a late mean CB0631 voltage gain of at least 0.1 mV for LB3c over LB3d, positive in ≥7/8 and ≥3/4 per initial reward in each cohort. Separately require the LB3c peak within 1 mV of threshold in ≥6/8 in both cohorts for near-threshold recruitment. Report PAM11 by the same criteria as a downstream diagnostic. Do not select a different time window after inspection. If response fails, trace event timing of bilateral CB0573 and left AN_GNG_30 before considering any synaptic change. If response passes but recruitment fails, quantify the remaining voltage gap without changing the model. Save recordings and document all failed integrity checks.

## Results

All 32 approaches verified. Whole-neuron early and late spike counts and MN9 reproduced exactly. No late spikes occurred in either target. Sampling was every 0.1 ms after the group update, before thresholding, in mV. The spike threshold was −45 mV. Both prespecified gates failed.

| Cohort | Cell | Early mean / peak gain (mV) | Late mean / peak gain (mV) | Positive late pairs | Closest late LB3c gap (mV) |
|---|---|---:|---:|---:|---:|
| bp | CB0631 | +0.209 / +0.316 | +0.193 / −0.472 | 6/8 | 11.261 |
| bs | CB0631 | +0.503 / +0.726 | +0.182 / +0.617 | 6/8 | 9.176 |
| bp | PAM11 | +0.007 / 0 | +0.0006 / ≈0 | 5/8 | 7.000 |
| bs | PAM11 | 0 / 0 | −0.019 / 0 | 1/8 | 7.000 |

CB0631 cleared the mean criterion but missed reliability in each cohort. No LB3c late peak came within 1 mV of threshold. The next comparison concerns event timing before any intervention. Adding the new recorder temporarily changed a legacy report path during editing. It was restored before publication. The voltage recorder checked against the original subtype archives.

Run block zero with `--relay-voltage --subtype LB3c` and repeat for LB3d. Repeat both with `--subtype-replication`. Score with `.venv/bin/python experiments/05_learning/49zzcy_voltage.py`. The [replay](49zzcy-replay.npz) is ordered by cohort bp then bs, panel LB3c then LB3d and history 0–7. Cell order is CB0631 then PAM11. [Results](49zzcy-results.csv)
