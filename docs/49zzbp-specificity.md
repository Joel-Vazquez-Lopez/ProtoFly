# 49zzbp · Does the bilateral CB0573 readout distinguish taste subtypes?

## Plan before recording

CB0573 detected both mixed panels. Compare two diagnostic stimuli based only on the local annotation table. Use LB3c (sugar annotation) and LB3d (high salt/heavy metal annotation). Select the lowest six root IDs with signed outputs on each side per type. Both panels have 12 active streams at 100 Hz with left then right in ascending ID order using the first 12 of the same 20 Poisson streams, other streams disconnected. Before contact preserve the original setup. At contact restore the original refractory periods then set only selected roots to zero as in 49zzbn. No changes to synaptic weights in the connectome or to learning. These are modeled stimulus classes. They do not establish the response to a chemical in a living animal.

Run both panels on the eight original sugar-delivered 49zzw forks with identical initial state, seeds, restored memory and approach. Verify sniff counts exactly, path and scores within 1e-7, original choice and contact. Count actual activity in all selected cells. Require every selected cell to fire in all eight late windows and the ratio of overall mean total spikes between panels to be within 0.9–1.1 for interpretation.

The fixed CB0573 rule (>0 late spikes on both sides) must detect ≥7/8 LB3c and ≤1/8 LB3d, with ≥3/4 detections and ≤1/4 false alarms per initial reward. Apply the same gate to MN9 ≥30. Report paired total and side-specific CB0573 spike differences, early and late PAM totals, and individual PAM increases with ≥1 spike mean difference, ≥7/8 positive pairs and ≥3/4 per initial reward. Report both response directions. No threshold fitting. A selective readout requires independent replication. If CB0573 fails, trace signed direct sensory convergence to both cells before interpreting the earlier successes. Never train the controller on these labels.

## Results

All approaches verified. Every selected neuron fired on every late contact (minimum 69 spikes). The panels had identical total late input counts per history, averaging 1,074.125. The initial scoring invocation stopped on an undefined index in the even-history check. Correcting it to index zero and rescoring the same recordings left the plan and trials unchanged.

**Bilateral CB0573 passed.** It detected 8/8 LB3c and 0/8 LB3d. MN9 detected 1/8 LB3c and 0/8 LB3d, failing sensitivity. Mean left/right CB0573 counts were 31.25/21 on LB3c and 0.125/0.125 on LB3d. The paired total difference averaged 52 spikes, positive on both sides in every history. Two LB3d contacts each triggered one unilateral spike on opposite sides.

Early/late PAM means were 8.375/72.375 for LB3c and 7.875/78.125 for LB3d. No individual passed the late paired criterion in either direction. A selective sensory response leaves native reward delivery unresolved.

[Contacts](49zzbp-contacts.csv) · [PAM counts](49zzbp-pam.csv) · [Independent histories](49zzbs-replication.md). Run `PYTHONPATH=src .venv-body/bin/python experiments/05_learning/49zv_taste.py --block 0 --subtype LB3c` and repeat with LB3d. Run `.venv/bin/python experiments/05_learning/49zzbp_specificity.py` to score 49zzbp and 49zzbq.
