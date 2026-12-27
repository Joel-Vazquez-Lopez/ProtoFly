# 49zzba · Does any PAM cell receive consistent positive sugar input?

## Plan before analysis

Use the original 49zzah matched contacts, with no release manipulation. Analyze all 307 PAM cells over the last 900 ms. Include all distinct signed incoming contacts from the 49j graph except the four disabled links. Confirm no target is a modified KC output target. Reconcile net contact-weighted spike differences against the 49zzai table. Report the total incoming sources for left PAM08 …028, the numbers active on empty and sugar across all eight histories, and the strongest contributors by sign. Also summarize active sources across targets.

Compare sugar minus empty positive contact-weighted spikes, net input and mean voltage. For a candidate require positive shifts on ≥7/8 pairs with ≥3/4 per initial reward for all three measures, positive mean positive-input and net shifts, and mean voltage shift ≥0.1 mV. Report all candidates, their activation and closest sampled gap. Flag as near threshold only when a measured sugar peak comes within 1 mV or crosses. Count how many silent cells never receive even one positive input spike on sugar. Report left and right separately. Do not equate aggregate contact products with timed synaptic effects or treat a screen across 307 cells as a replication. If no joint candidate passes, prioritize the stage with the largest attrition. No behavioral change.

## Results

No cell passed all three gates. The biggest loss occurred at the first stage. Only two right PAM13 cells had consistent positive-input gains. Only …857 also passed net input. Neither passed voltage or came within 1 mV of threshold. Their mean shifts were +0.054 mV (…403) and +0.049 mV (…857). No cell passed the voltage gate independently.

| Population | Silent across both arms | Silent and no positive source fired on sugar | Positive gate | Also net | Also voltage |
|---|---:|---:|---:|---:|---:|
| Left 154 | 151 | 67 | 0 | 0 | 0 |
| Right 153 | 148 | 70 | 2 | 1 | 0 |

Median signed source counts were nine left and seven right. Both sides had median two active sources on sugar and two on empty, with median one active positive source on sugar. Left PAM08 …028 had 13 signed sources. Only …250 (720575940610711250, signed weight −10 contacts) fired, with four spikes across sugar windows and two on empty. No positive input arrived in the scored intervals. This describes the current sign map and these sampled windows. See the [anatomical coverage audit](49zzbb-coverage.md).

[Targets](49zzba-summary.csv) · [Paired inputs](49zzba-pairs.csv) · [PAM08 sources](49zzba-pam08.csv). Run `.venv/bin/python experiments/05_learning/49zzba_recruitment.py` with the original 49zzah recordings and 49j graph.
