# 49zzek · Do silent PAM cells share a missing excitatory source?

## Plan before analysis

Use the 135 endpoints with no effective late LB3c positive arrivals in 49zzei. Distinguish no positive edges, silent sources and sources active only outside the effective arrival window. Verify each positive connection and target identity with 49zzeb and 49zzei. Count coverage by hemisphere and cell type. Report overlap of the missing positive-source set with the 49zzeb reliable path relays. List structural in-degree and total positive weight per target. Measure the strongest possible isolated unitary voltage from a single simultaneous volley on every positive edge at rest, using the exact kernel and excluding repeated spikes. This is a diagnostic of convergence, not an upper bound on trains.

For targets with positive edges rank individual source roots by unique targets covered then total weight and ascending ID. Greedily choose up to five roots by incremental coverage with the same ties. Require one source to cover ≥25% or the five to cover ≥50% of eligible missing targets, and require those sources to have no late positive arrivals under either panel for a common silence explanation. Report LB3d exceptions. Rank candidate sources separately by hemisphere for context. If coverage is diffuse, prioritize the upstream population rather than engineering individual gains. This is a descriptive structural audit of the model, with no simulation changes.

## Results

Of the 135 cells without positive arrivals on LB3c, 26 had no positive edge. The other 109 had structurally positive inputs but no active ones in the effective late window on either panel. None had a late spike from a positive source just outside the arrival window. Among these 109, the right DPM source covered 43 targets and left DPM added 15 more. Together they covered 58/109 (53.2%). Both coverage gates passed. The greedy five covered 70/109. Hemisphere-specific selection gave left DPM 23/51 left targets and right DPM 28/58 right targets. Neither DPM received a reliable first edge in the 49zzeb path screen.

Seventeen missing targets per hemisphere had at least one path with a positive last edge in 49zzeb. Four left targets had joint passes. A simultaneous single volley on every positive edge could cross at only three right and zero left targets. This calculation says nothing about repeated firing. Anatomical coverage alone cannot show whether either DPM can deliver a reward signal. [Bilateral input audit](49zzel-dpm.md)

Run 49zzek_coverage.py. [Target types and volley magnitudes](49zzek-targets.csv) · [Greedy source order](49zzek-sources.csv)
