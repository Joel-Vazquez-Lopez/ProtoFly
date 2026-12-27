# 49zzbe · Can event timing distinguish sugar after removing a shared APL input?

## Plan before event recording

49zzbd identified two APL roots with almost identical dominance on sugar and empty recordings. Keep the recurrent model unchanged. Use all 163 distinct sources dominated by either APL under the sugar criterion, and the same eight 49zzah pairs. Record input events and pre-threshold voltage, g and refractory state for the final 900 ms of contact at 0.1 ms resolution, including events already in flight. Preserve the observed initial state. Verify original whole-brain sniff counts, choices, path and scores within 1e-7, contact and exact early and late spike counts against 49zzah. Require signed weights and event delays checked against the running model. Never assume a positive net count predicts a spike.

Apply the 49zzav linear reconstruction only to paired silent, non-refractory traces with maximum error ≤1e-6 mV. Report exclusions by side and condition. Use the exact incoming events to compute the first strict crossing of −45 mV after removing only the dominant APL contribution in replay. Stop inference at that first crossing. Report sugar-only, empty-only, both and neither counts per source. Require at least 7/8 sugar-only pairs with ≥3/4 per initial reward and no empty crossing for a candidate. Require all eight pairs reconstructed for qualification. Report the reciprocal empty-only screen as a specificity check, and the distinct PAM targets of candidates. Require at least five qualifying sources and more sugar-selective than empty-selective sources before considering a narrowly targeted recurrent diagnostic. Otherwise leave the connections intact and prioritize taste-specific upstream activity. This is post-selection on a small cohort and cannot establish native learning.

## Results

**Keep both APL inputs intact.** All 16 trials matched the archives. All 2,608 windows were silent, non-refractory and reconstructed within 4.50 × 10⁻¹² mV. No exclusions occurred in either condition on either side.

| Source side | Sugar only | Empty only | Both | Neither | Best sugar only per cell |
|---|---:|---:|---:|---:|---:|
| Left | 8 | 9 | 65 | 630 | 1/8 |
| Right | 8 | 9 | 94 | 481 | 2/8 |

No sugar or reciprocal candidate reached the gate. Both sets therefore reached zero candidate PAM targets. The best reciprocal counts were 3/8 left and 2/8 right. These are first crossings in a fixed-input calculation. A live recurrent intervention might change subsequent inputs. The paired results give no reason to attempt that intervention. Continue with [upstream response mapping](49zzbf-reach.md).

[Windows](49zzbe-windows.csv) · [Per-source counts](49zzbe-summary.csv) · [Sparse retained events](49zzbe-events.npz). Event row indexes are zero-based in window file order. Step zero is the first sample 100 ms after contact, each step lasts 0.1 ms, and −1 denotes no crossing. The initial state precedes step zero by one step. The checks independently replay retained events from this state.

From the repository root run `PYTHONPATH=src .venv-body/bin/python experiments/05_learning/49zv_taste.py --block 0 --apl-probe` and repeat for block 1 with the local archives. Score with `.venv/bin/python experiments/05_learning/49zzbe_apl.py`.
