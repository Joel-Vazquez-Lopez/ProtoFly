# 49zzac · What reaches the first weak relay?

## Plan before input analysis

The paired late DM1 contrasts in 49zzx showed that nine motor paths first weakened at step 1 and three at step 2. Several relay counts were identical across all paired histories. Separate silence, unchanged firing and opposing inputs at the distinct first weak relays. Include LHCENT3 as the passing comparison. This is post-selection on observed output. Do not treat repeated routes as independent evidence.

At each selected node sum signed anatomical contact count × presynaptic spike count over all its inputs in each sample. Separately sum the contribution from its immediately preceding cells on the frozen motor paths, the remaining inputs, excitatory inputs and inhibitory inputs. Check that the selected nodes have no altered incoming weights in the running model. Exclude the four disabled links. Compare rewarded minus unrewarded samples of the same odour at late paired offsets for DM1 and DM4, aligned by expected sign at the relay. Verify exact reconciliation. Mark a relay silent only if both arms total zero output spikes across all 16 comparisons. Report invariant but active separately.

Call route input consistent if its signed change is positive in ≥12/16 with ≥5/8 per side and a positive mean. Apply the same gate to net signed input. Flag mean cancellation when route input passes but other inputs oppose it and reduce its mean by at least 50%. Report relative size of the route contribution versus all absolute incoming contact-weighted spikes. If route input passes but the relay is silent, prioritize insufficient effective drive for future membrane-level testing. Count products omit spike timing, decay, thresholds and other input streams and cannot establish the membrane mechanism. No artificial gain or connection changes.

## Results

All six selected DM1 route inputs passed. Four showed cancellation. No DM4 route input passed. Values below are sign-aligned mean differences in contact-weighted spikes. The final column totals raw output spikes across both arms.

| Cell | Route | Remaining | Net | Output |
|---|---:|---:|---:|---:|
| CB1308 | 360.94 | 2.69 | 363.63 | 0 |
| SMPp&v1A_P03 | 228 | −328.06 | −100.06 | 0 |
| PPM1201 | 604.38 | −518.25 | 86.13 | 645 |
| LHCENT3 | 380 | 2290.75 | 2670.75 | 4340 |
| CRE012 | 48 | −204.75 | −156.75 | 38 |
| SMP456 | 30 | −74.13 | −44.13 | 0 |

At PPM1201 the remaining inputs offset 86% of the mean route difference. The net sign agreed in 8/16. CB1308 retained a consistent net difference (14/16) despite silence. This motivated [voltage recording](49zzad-voltage.md). No invariant active cell was found across all 16 DM1 pairs.

Run PYTHONPATH=src .venv/bin/python experiments/05_learning/49zzac_input.py with the local 49zzw archives and connectivity. [Inputs and shares](49zzac-input.csv) · [Paired counts](49zzac-pairs.csv)
