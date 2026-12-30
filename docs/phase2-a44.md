# A44 · Trace the three reversed comparisons

## Plan before simulation

Rerun the three A43 unordered histories in both original and reversed sequence at frozen A39 settings, collecting spikes by side for the Orco-like sensory population, AL projection neurons (ALPN with annotated left/right side), the six A16 steering pairs, and all direct nonzero DNa02 inputs. Require exact agreement with A39/A42 data on stored events and pooled sensory windows. Require exact DNa02 single-cell replay using A04 edges. Compare all four cue slots with particular attention to the failed one from each history. For sensory populations report per-cell rates by side. For the six pairs orient by target and sign, weighting by contacts. Report all-source signed contact × spike arrivals, raw DNa02 and clipped commands. For each measure compare left-high minus right-high of the lateral difference.

Require positive ordering in every failed pair to claim directional information is preserved at that measurement. Identify where ordering first fails descriptively. ALPN cell body side need not be stimulus side and the recorded stages are not a serial anatomical chain. Use A07 replay omitting each of the six types separately at the failed epoch only, preserving prior neural state. Flag a type only if its omission restores both signs on at least two of the three failed pairs. No decoder or network changes. No selection of additional histories by outcome.

## Results

All six full-network reruns matched the stored events and pooled sensory windows exactly. Isolated DNa02 replay matched all ticks. The three failed pairs had positive differences in measured antennal and ALPN lateral responses between left-high and right-high sequences. The raw ALPN lateral difference itself was negative even on left-high cues. Preserved relative ordering does not imply correct absolute sign.

| Seed / slot | Antennal ordering (Hz) | ALPN ordering (Hz) | Six inputs | All signed inputs | DNa02 ordering (spikes) | Clipped ordering |
|---|---:|---:|---:|---:|---:|---:|
| 639001 / 70 | 32.69 | 6.54 | +145 | +4,304 | +5 | −1.0 |
| 639002 / 60 | 32.47 | 2.12 | −3,854 | −1,197 | −3 | −1.4 |
| 639003 / 60 | 31.93 | 2.92 | −984 | +2,018 | −6 | −3.2 |

The first reversed comparison appeared at clipping in one case and was visible in the six input types in two. The total signed arrival difference can disagree with the spike ordering because timing and refractory state matter. None of the 18 isolated omissions restored both signs. The histories were selected for failures, so these frequencies are not population estimates.

[Rates](phase2-a44-rates.csv) · [Paired comparisons and omission tests](phase2-a44-paired.csv)
