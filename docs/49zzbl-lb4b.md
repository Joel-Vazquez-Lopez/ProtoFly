# 49zzbl · Where does LB4b enter the reward circuit?

## Plan before analysis

Trace root 720575940624963786 and all annotated LB4b cells in the local model. Check class, side, sign and exact membership in the taste stimulation list used by 49zv. Count positive, negative and unsigned incoming links, direct downstream PAM connections and positive routes via CB0643. Verify graph weights against 49zzbh for the focal connection. Compare early and late spike counts across all eight paired 49zzah recordings, separately for both sides. Reconcile late spikes with arrivals up to the 1.8 ms delay at both window boundaries using recorded 49zzbh event times.

Require ≥7/8 late sugar increases with ≥3/4 per initial reward and a mean increase of at least one spike. Classify any directly stimulated root as an externally driven sensory input regardless of reliability. An endogenous relay also needs a positive edge from a responsive stimulated source and no direct stimulation. Report missing evidence separately. If directly stimulated, check how much of the CB0643 response depends on this particular input using paired fixed-event subtraction before considering any intervention. Leave model parameters unchanged.

## Results

**The focal LB4b is directly stimulated.** The contact rule applies a hand-set 100 Hz Poisson stream on sugar, zero otherwise, with direct voltage kicks of 250 times the model synaptic unit and zero refractory period for reference cells. Root 720575940624963786 is a left gustatory afferent annotated putative attractive. It has five positive, six negative and one unsigned incoming edge. Four positive predecessors were responsive stimulated cells. Direct stimulation prevents attributing its activity to them.

| LB4b population | Directly driven | Reliable | Early sugar mean | Late sugar mean | Empty means |
|---|---:|---:|---:|---:|---:|
| Left, 4 | 4 | 4 | 10.344 | 92.344 | 0 |
| Right, 6 | 0 | 0 | 0 | 0 | 0 |

Means are spikes per cell per contact. No LB4b directly contacted PAM. Only the focal cell had a positive edge to left CB0643 (six contacts, verified 1.65 mV kick in g). CB0643 has positive edges to two left PAM10 roots, …501 and …745, of seven and eight contacts respectively. Its silence breaks this route.

The focal cell produced 84 early and 768 late spikes across sugar trials, zero on empty. Of 768 late spikes, 765 were represented in the integrated events. Zero events entered from before the late window. Three late spikes were inferred beyond the recorded arrival cutoff. The offset includes 1.8 ms delay plus one 0.1 ms integration step. The archive lacks independent timestamps for the last three spikes. Other cells have −1 in the boundary columns.

[Cells](49zzbl-summary.csv) · [Windows](49zzbl-windows.csv) · [Targets](49zzbl-targets.csv) · [Subtraction](49zzbm-sensory.md). Run `.venv/bin/python experiments/05_learning/49zzbl_lb4b.py` with the local graph, annotation table, 49zzah and 49zzbh archives.
