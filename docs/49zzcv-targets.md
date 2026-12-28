# 49zzcv · Where does the CB0573 signal survive?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Enumerate every nonzero outgoing signed edge of both CB0573 roots in the 49zzbl graph. Exclude self-connections, the two detectors and stimulated LB3c/LB3d roots as relay candidates. Verify detector counts on each archived late window. For every other direct target require a paired mean LB3c minus LB3d gain of ≥1 spike, positive in ≥7/8 and ≥3/4 per initial reward, separately in both 49zzbp and 49zzbs. Report by source side and deduplicate shared targets. Count direct links to all 307 PAM roots and direct target-to-PAM edges excluding modified KC sources. Report replicated relays with positive edges on both steps. No inference of causality from coactivity. If none pass, identify whether the route lacks structural connectivity or reliable spiking. If one passes, prioritize paired disconnection before assigning a role.

## Results

Left CB0573 reached 199 targets, of which 31 passed both cohorts. Right reached 202 with 27 passes. There were 290 distinct targets and 41 distinct passes. Neither detector contacted a recorded PAM directly. Both had the same single positive two-edge relay to PAM, left CB0631 (720575940638663221). It had zero spikes in all 32 late windows. Thus none of the 41 reliable targets supplied such a route. This screen does not exclude longer paths.

[Edges and spike counts](49zzcv-targets.csv) · [Relay audit](49zzcw-cb0631.md). Run `.venv/bin/python experiments/05_learning/49zzcv_targets.py` with the local graph and original recordings.
