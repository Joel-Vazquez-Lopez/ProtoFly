# 49zzgy · Signed inputs to right LHAD1b5

## Plan before analysis

Trace fixed nonzero inputs to 720575940624282367 over the 112 archived 49zzfs contacts. Count arrivals within the recording using the 19-tick delay convention. Verify its outgoing spike train against the PAM archive. For each input use signed weight times arrival count. Also test summed excitation, signed inhibition, total, positive-only peak and signed peak from rest, and outgoing counts. Verify summed drive and replay against the 49zzfv filter and a direct recurrence. No weight edits.

For A, B and full LB3c versus corresponding LB3d, and full LB3c versus omission, require the same direction with ≥7/8 strict wins including ≥3/4 per initial reward and matching mean direction in each cohort for every comparison. Report both directions and ties. If positive drive passes but total fails, test interference by inhibition. If only individual sources pass, compare their sum and remainder. If no source or pool passes, trace the active inputs one step further upstream. This exploratory screen cannot prove causal cancellation or generalization.

## Results · no reliable input contrast

Ten of 19 fixed edges carried arrivals. Both right MBON07 cells supplied inhibition with signed weights −63 and −54. The other active inputs were right LHCENT1 and seven positive projection or lateral horn inputs. No individual contribution, positive sum, negative sum, net, passive peak or emitted count passed in either direction. Output reached right PAM11 on 106/112 contacts, with zero to nine arrivals per contact. The net contrast changed sign between cohorts even on subset A. This test cannot rule out a timing code. [49zzgz](49zzgz-upstream.md) traces all ten active sources.

Run experiments/05_learning/49zzgy_lhad.py. [Edges](49zzgy-edges.csv) · [Replay](49zzgy-replay.npz) · [Inputs](49zzgy-sources.csv) · [Totals](49zzgy-summary.csv) · [Contacts](49zzgy-contacts.csv)
