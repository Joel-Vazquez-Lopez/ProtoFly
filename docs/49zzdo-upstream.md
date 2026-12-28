# 49zzdo · What supplies CRE011 and SMP177 before contact?

> Scope note. The historical graph excluded fixed MBON outputs. See [49zzec](49zzec-scope.md) for corrected estimates and the effect on this result.

## Plan before analysis

Use the verified 49zzdn pre-contact counts once per paired history. For each of the four frozen leading sources compute signed input products from unmodified edges in the last 500 ms of approach. Include zero-count edges. Check spike totals against the public pre-contact extract and graph identities. Freeze the top three positive presynaptic roots on bp separately for each target, breaking ties by ascending ID. Report absolute positive and negative drive and each frozen share on bs. Inspect whether there are reciprocal positive links, self-loops or inputs from the other three leading sources.

Call a single source dominant if it stays largest and contributes ≥50% of total positive input in both cohorts. Separately test whether the four leading cells themselves account for ≥50% of each target's positive input in both cohorts. Only if the latter passes for all four is a four-cell recurrent intervention warranted. Otherwise follow the dominant upstream sources or inspect whether a larger recurrent set carries the input. This observational screen does not prove that firing can persist without external drive.

## Results

Neither dominance gate passed. Among 1,501 incoming edges, 138 positive edges had a positive reverse link and none was a self-loop. The four leading cells supplied just 9.80% and 10.15% of right SMP177 positive input in bp and bs, and 11.98% and 11.81% on the left. The fractions for right CRE011 were 42.80% and 42.49%, and for left CRE011 48.99% and 48.98%.

The top source for right SMP177 was right M_spPN4t9 (11.17% and 10.99%). Left SMP177 received 10.00% and 9.88% from right LAL115. On each side the largest input to CRE011 was the same-side SMP177, contributing about 34%. A four-cell intervention was not warranted.

[Inputs](49zzdo-inputs.csv) · [Frozen top three and totals](49zzdo-summary.csv) · [Larger component](49zzdp-core.md). Run `.venv/bin/python experiments/05_learning/49zzdo_upstream.py`.
