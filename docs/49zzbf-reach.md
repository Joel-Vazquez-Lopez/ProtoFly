# 49zzbf · Where does reliable taste activity reach PAM inputs?

## Conditional plan before scoring

If 49zzbe fails its sugar-specific gate, leave APL intact. Start from the eight 49zzah paired final 900 ms windows. Screen every non-PAM, non-stimulated neuron for a sugar increase of ≥1 spike on average and positive differences in ≥7/8 pairs with ≥3/4 in each initial reward group. Repeat with the conditions reversed. Verify the sugar screen against all corresponding 49zzai node records. This exploratory screen reuses the same histories. It cannot validate generalization.

Use the 49j signed graph with the four disabled links removed. Unlike the earlier three-edge search, include all positive contact strengths and impose no path requirement upstream of responding cells. For each response direction enumerate direct positive edges to any of the 307 PAM cells and positive paths through exactly one intermediate. Exclude PAM, stimulated and repeated intermediate cells and omit edges into modified targets. Report distinct responders, intermediates, PAM targets and endpoint sides. Separately count paths with ≥5 contacts on each edge. Record intermediate spike reliability in the same direction, and silence across both contacts. No inference of causality from reach.

Prioritize direct recruitment if at least one sugar responder directly reaches PAM and sugar reaches more distinct direct targets than the reciprocal screen. Otherwise prioritize the same comparison on two-edge routes with a passing intermediate. If neither passes, rank silent intermediates by summed incoming positive contact count from distinct sugar responders times their mean spike differences, breaking ties by ascending root ID. Look for an untested silent intermediate with ≥5 contacts on both edges before considering any additional recording. Flag previously tested 49zzau cells. Do not alter the circuit or controller.

## Results

**Neither route comparison passed.** Of 138,928 eligible neurons, 473 increased reliably on sugar and 832 increased reliably on empty contacts. The earlier node screen reproduced exactly. Every qualifying path already had at least five contacts per edge in the supplied graph.

| Direction and route | Paths | Responders | Intermediates | PAM left | PAM right |
|---|---:|---:|---:|---:|---:|
| Sugar direct | 3 | 2 | — | 0 | 3 |
| Empty direct | 42 | 5 | — | 6 | 32 |
| Sugar via one relay | 828 | 50 | 109 | 98 | 120 |
| Empty via one relay | 2,035 | 74 | 161 | 120 | 128 |
| Sugar via passing relay | 1 | 1 | 1 | 0 | 1 |
| Empty via passing relay | 235 | 24 | 5 | 6 | 32 |
| Sugar via silent relay | 520 | 46 | 76 | 87 | 89 |
| Empty via silent relay | 854 | 55 | 103 | 104 | 116 |

Right MBON26 reached two PAM13 cells directly. Right CRE076 reached one PAM06. The only two-edge sugar route with a responding relay ran from MBON26 through CRE076 to that same PAM06. These responses do not establish that PAM fired or that a route conveyed reward. The reciprocal screen measures higher firing on empty contacts, which can include suppression on sugar.

The four highest-ranked silent relays already had recordings. The leading previously unrecorded cells were right LAL119 (1,121.75) and left CB0643 (241.875) in mean contact-weighted spike differences. [49zzbg](49zzbg-net.md) checks all signed inputs before recording.

[Responders](49zzbf-cells.csv) · [Paths](49zzbf-paths.csv) · [Silent relay ranking](49zzbf-rank.csv). Direct paths use mid = −1 and repeat the single weight in both columns. Differences d0 through d7 follow the indicated direction. Reproduce with `.venv/bin/python experiments/05_learning/49zzbf_reach.py` using local 49j, annotations and 49zzah data.
