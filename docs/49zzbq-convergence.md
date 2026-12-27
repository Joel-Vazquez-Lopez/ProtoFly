# 49zzbq · Which sensory subtypes can reach CB0573 directly?

## Plan before analysis

Use the two CB0573 roots from 49zzaj and the four panels in 49zzah, 49zzbn and 49zzbp. Count signed direct edges from each selected cell to each side, retaining zero and absent edges separately. Calculate signed contact-weighted late spike counts from the selected inputs and all remaining inputs. Verify no modified KC outputs enter either cell and exclude the four disabled links. Compare matched LB3c and LB3d records in both directions. Report each panel's receptor and CB0573 counts and direct input by type. Distinguish anatomical absence, inactive sources and active drive.

Call a direct input dominant only if positive selected drive is at least half the total positive input on ≥7/8 histories with ≥3/4 per initial reward. Require positive total in each counted window. If this fails on either side, trace indirect positive sources. If it passes for both panels on both sides, check whether cross-subtype convergence limits specificity. Do not equate signed counts with voltage or infer causality from association.

## Results

All present panel edges to CB0573 were positive. The selected cells fired in each subtype trial. The left/right counts of present edges were 6/5 on the reference panel, 6/3 on the balanced panel, 6/2 on LB3c and 2/1 on LB3d. Missing edges are marked separately in the link table.

| Panel | Left direct / remaining signed | Right direct / remaining signed | Majority windows L / R |
|---|---:|---:|---:|
| Reference | 6,149.625 / 4,130.625 | 5,259.125 / 7,357.125 | 0 / 0 |
| Balanced | 5,494.5 / −897.25 | 3,256.125 / −436.5 | 8 / 2 |
| LB3c | 4,450 / 3,128.625 | 982.125 / 4,463.25 | 0 / 0 |
| LB3d | 1,094.5 / −2,915.5 | 966.625 / −3,246.875 | 0 / 0 |

Means are contact-weighted spikes. On the right, direct input differed by just 15.5 while remaining signed input differed by 7,710.125. On the left the corresponding differences were 3,355.5 and 6,044.125. Reversing the contrast negates those estimates. Neither subtype met the direct dominance gate. Follow [indirect drive](49zzbt-indirect.md).

[Inputs by history and type](49zzbq-inputs.csv) · [Anatomical links](49zzbq-links.csv). Reproduce with the [49zzbp scorer](49zzbp-specificity.md).
