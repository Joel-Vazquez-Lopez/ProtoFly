# 49zzg · Which MBONs carry the effect of experience?

## Plan before analysis

Use 49zzc and 49zzf counts against the same physical no-update controls. The first two 49zzf episodes were already visible at planning. Keep the 11 primary window observations. For each MBON subtract its no-update target-minus-alternative count difference from the corresponding learning difference. Multiply by the frozen coefficient to obtain that cell's signed contribution to the change in target margin. Reconcile all 30 contributions against the observed score change within 1e-7 per episode. Report all root IDs with annotated side and cell type. Split left and right by **neuron** side, separate from source location. Count offsets as negative contributions.

Call one side dominant only if it supplies over two thirds of gross positive contributions (sum positive cell means, before cancellation) in both arms. Report positive shifts by side and the leading cells. Drop each side offline by setting its coefficients to zero in the raw learned decision. Require ≥10/11 intended choices including ≥4 for each target to call the remaining side sufficient on these observations. Ties fail. Neither score decomposition nor offline removal is a causal intervention on the network.

## Results

Exact reconciliation passed for all 22 window observations. Right MBONs dominated the gross positive shifts in both arms. Their contribution was positive on 10/11 standard and 11/11 stronger trials. Left MBONs shifted from a small net opposing contribution to a positive one. Of the 0.163 increase in mean score shift, 0.136 came from the left side. Dominance of the overall change and the source of the additional improvement are different measurements.

| Gain and cell side | Mean net shift | Gross positive share | Positive shifts | Side alone, DM1 / DM4 correct |
|---|---:|---:|---:|---:|
| Standard left | −0.069 | 2.8% | 5/11 | 3/5 and 1/6 |
| Standard right | +0.375 | 97.2% | 10/11 | 4/5 and 6/6 |
| Stronger left | +0.067 | 18.5% | 7/11 | 2/5 and 4/6 |
| Stronger right | +0.402 | 81.5% | 11/11 | 4/5 and 6/6 |

Only the right-only calculation passed the sufficiency threshold. Two right MBON07 cells and one right MBON02 cell led both arms, the same cell types highlighted in [49j](49j-activity.md). Together they contributed +0.336 at standard and +0.366 at stronger modulation. All figures include the frozen reader coefficients. The anatomy alone does not specify those coefficients.

[Per-cell means, coefficients and IDs](49zzg-cells.csv) · [Per-episode contributions](49zzg-contributions.csv) · [Fresh reduced score test](49zzi-sparse.md). Run `.venv/bin/python experiments/05_learning/49zzg_sides.py` after 49zzf with the same FlyWire annotations used in 49j.
