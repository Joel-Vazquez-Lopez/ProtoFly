# 49zzs · A second change in the same histories

## Conditional plan before simulation

Run only if 49zzp passes every gate. Histories 0 and 1 already passed the paired late test at planning. Continue only the moving branch of each of the four original histories, reconstructing the trace immediately after S+3 using the actual recorded outcome. This tests relearning, with no reset of the trace. Keep the 49zzp controller unchanged. At S+4 fork again. Restore sugar to the initial odour in one branch and keep it on the newer odour in the other. Observe four episodes per branch and history. No extra omission. Use seeds 494001 + 100 × history + offset 0–3. Generate four binary layout and order draws per history with NumPy default_rng(494010 + history) and default_rng(494020 + history) respectively. No reward information before taste.

Require exact inherited traces, pre-taste counts, scores and paths at the second fork, path reconstruction, score replay within 1e-7, minimum upright ≥0.8, ≥29/32 correct taste classifications, all eight initial branch outcomes classified correctly and ≥3/4 histories still reaching the newer patch at the fork. Apply the same paired late thresholds as 49zzp at offsets +2 and +3 (≥6/8 total, ≥3/4 per initial odour and at least one per history). Report first paired success by history. These are extensions on the same histories, not four more independent histories. If 49zzp fails, do not launch.

## Disposition

Not run. Only two of four histories returned immediately after the omitted reward in 49zzp. The original stability criterion required three. The second change remains an untested extension.
