# 49zzgd · Does a reliable spike contrast reach the silent PAM inputs?

## Plan before analysis

From the archived 49j signed edges exclude the four walking cuts, the exact 49zzfy plastic pairs and zero weights. For every one of the 15 incoming positive edges to the two 49zzgc targets, inspect all fixed afferents to the source, including DPM and PAM inputs. Exclude directly stimulated cells from candidate status. Check edge identities and timing counts for the ten eligible sources against 49zzfv. Use all 112 contacts.

Compute presynaptic spike counts with a first voltage effect before 1000 ms, matching the 49zzfv window. For signed weighted contributions and net inputs require positive means and ≥7/8 strict wins with ≥3/4 per initial reward for LB3c over LB3d in both subsets and full and over omission in full, in both cohorts. Report decreases separately. For each target identify the reliable positive individual contribution with highest minimum cohort/condition mean, breaking ties by source then relay root. Report whether any reliable contribution survives summation at the relay. Verify the two CB0573 sources separately. This tests where a recorded contrast arrives, not whether an edge causes firing. If summed signals fail, quantify cancellation rather than choosing a gain.

## Results · reliable contributions stop at left CB0631

Of 5,721 distinct fixed afferent edges, three positive contributions and no decreases passed. All three converge on left CB0631 upstream of left PAM11. Right CB0542 led with a minimum group mean of +96 weighted counts. Right and left CB0573 contributed at least +55.125 and +26.875 respectively. No individual contribution passed upstream of right PAM12. The two shared DPM cells are counted once in edge totals and separately by target in the relay table.

At CB0631 the passing trio averaged +425.67 and all other contributions averaged −87.27, leaving +338.41 overall. The total favored LB3c in 51/64 paired comparisons and missed the consistency criterion. These comparisons reuse full LB3c against two controls. No relay total passed in either direction. The [earlier subtraction](49zzfp-windows.md) and [voltage check](49zzda-exclusion.md) caution against assuming that removing competing drive would yield selective firing.

The next decision is whether the modeled PAM outputs have any direct mechanism to modulate KC synapses independently of the external update. Audit the synapse equations and compare the baseline and programmed effects before modifying dynamics or introducing a new rule.

Run 49zzgd_boundary.py. [Edges](49zzgd-edges.csv) · [Counts](49zzgd-replay.npz) · [Contrasts](49zzgd-scores.csv) · [Relays](49zzgd-relays.csv) · [Leader](49zzgd-leaders.csv)
