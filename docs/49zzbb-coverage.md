# 49zzbb · Are zero-weight inputs hiding sugar-responsive sources?

## Plan before analysis

Use the local merged 49j edge list, original neuron labels and the two earlier experiment 32 annotation sources. For all 307 PAM targets verify signed edge weights against the running sign map and raw aggregated contact counts. Count anatomical inputs, missing or unmapped signs, active zero-weight inputs during the original last 900 ms sugar contacts and how many receive a positive sign from both alternative sources. Require identical positive sign under both maps to treat a currently silent link as a potential positive contribution. Report missing, disagreeing and negative signs separately. This audit leaves all synapses unchanged.

For the 137 cells silent with no positive source firing on sugar in 49zzba, test whether at least half have a firing input newly positive under both maps. Screen all targets for consistent additional positive input and positive total after including those links, using positive mean sugar-minus-empty difference and ≥7/8 positive pairs with ≥3/4 per initial reward for each. Require at least one such target and the half-coverage criterion before prioritizing a full sign-map replay. Report PAM08 …028 separately. Static reweighting cannot predict altered recurrent activity. If the screen fails, trace why the existing excitatory sources were silent before modifying signs.

## Results

**Do not change the sign map.** All 4,282 anatomical source-target pairs matched the raw merged counts and original model signs. Left PAM had 16 zero-weight inputs out of 2,238 and right PAM 35 out of 2,044. All 51 were missing neuron labels. No other unmapped labels occurred. Alternative maps agreed in sign for all 51 (28 negative and 23 positive, none unknown). Of 24 zero-weight sources active on sugar, 18 were positive by both maps. These are counts of connections, so a source can count more than once.

Only 4/137 selected targets would acquire any positive activity from these links. No additional positive-input contrast passed the consistency gate. Left PAM08 …028 had no zero-weight inputs at all. Missing labels cannot account for this target's lack of positive activity under fixed recordings. The screen does not address effects propagated from changes upstream.

[Coverage](49zzbb-coverage.csv) · [Paired projected differences](49zzbb-pairs.csv). Run `.venv/bin/python experiments/05_learning/49zzbb_coverage.py` with the original 49zzah archives, graph and local experiment 32 data.
