# A83 · Can a final walking step use a pending turn?

## Plan before analysis or A81 body scores

The A73 development audit found some errors where walking did not overlap useful turn commands. Use the same A57 recordings and A81 motor memory. Test one extra 50 ms walking sample at a transition from walking to stopped. Require A71 walking in the immediately preceding sample, no current A71 suppression, two consecutive active samples with normalized absolute contrast ≥0.4 and the same dominant antenna, and a nonzero current A81 motor target compatible with that side. Do not feed the added walking sample back into the decision. Keep A81 steering, gait and selective restart interpolation. Never start a bout from rest. No scoring labels, schedule, future movement or odour identity enter the rule.

First require at least one additional reversal with a positive filtered sum during walking over A81, no decrease on either side or initial count, no lost clean command pauses or timely sequences, no change on silent samples, and no more than 5% extra walking samples during strong input relative to A81. Record every addition and affected turn. If the screen passes and at least five minutes remain when the A81 workers exit, run all 16 histories. Otherwise report only the screen. Do not reuse the independent panel.

For a body pass require all ten A72 mechanical gates including 16 upright, ≥118/135 correct, ≥54 left, ≥59 right, ≥4 full physical passes and at least one more correct reversal than A81. Report gains and losses against A81, small angles, late accuracy, speed, historical criteria and any falls. No change to defaults.

## Command result

Passed. All 50 additions occurred in strong epochs, increasing walking from 1,054 to 1,104 samples (+4.74%). There were no silent changes. Clean pauses stayed at 16/16 and timely sequences at 15/16. Positive walking sums increased from 117 to 119 of 135 with two right gains (657010 epoch 7 and 657016 epoch 6), no losses and no left change. One initial right direction improved (657014). These are filtered commands. Physical outcomes are scored independently.

[Additions](phase2-a83-additions.csv) · [Epoch screen](phase2-a83-screen.csv) · [Command summaries](phase2-a83-commands.csv)

## Physical result

**Failed.** All 16 stayed upright, paused, advanced and recovered, with 15 correct initial turns and 15 timely sequences. Median speed rose from 10.058 to 10.547 mm/s. Reversals dropped from 115 to 108/135 (55/67 left and 53/68 right). Four improved, eleven worsened and 120 tied. Three correct turns were below 0.05 rad. Late turns fell from 41 to 37/48. Only 657016 passed a full history. The mechanical panel missed right and total accuracy. A57 missed right, pooled, mean and full criteria.

Both newly positive reversal command sums and the newly positive initial command were already physically correct with memory alone. The extra steps increased those angles but could not gain those signs. Seven losses and three gains occurred without an extra step in the current reversal. See [A84](phase2-a84.md). The archive uses the mode name memory because the steering rule is identical to A81. Experiment number distinguishes the walking rules.

[Paired turns](phase2-a83-paired.csv) · [Histories](phase2-a83-histories.csv) · [Gates](phase2-a83-gates.csv) · [Epochs](phase2-a83-epochs.csv) · [Restarts](phase2-a83-restarts.csv) · [Body](phase2-a83-memory.npz)
