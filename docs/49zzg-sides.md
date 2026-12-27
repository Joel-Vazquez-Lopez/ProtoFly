# 49zzg · Which MBONs carry the effect of experience?

## Plan before analysis

Use 49zzc and 49zzf counts against the same physical no-update controls. The first two 49zzf episodes were already visible at planning. Keep the 11 primary window observations. For each MBON subtract its no-update target-minus-alternative count difference from the corresponding learning difference. Multiply by the frozen coefficient to obtain that cell's signed contribution to the change in target margin. Reconcile all 30 contributions against the observed score change within 1e-7 per episode. Report all root IDs with annotated side and cell type. Split left and right by **neuron** side, separate from source location. Count offsets as negative contributions.

Call one side dominant only if it supplies over two thirds of gross positive contributions (sum positive cell means, before cancellation) in both arms. Report positive shifts by side and the leading cells. Drop each side offline by setting its coefficients to zero in the raw learned decision. Require ≥10/11 intended choices including ≥4 for each target to call the remaining side sufficient on these observations. Ties fail. Neither score decomposition nor offline removal is a causal intervention on the network.
