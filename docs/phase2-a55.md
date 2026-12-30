# A55 · Unpredictable odour changes in independent histories

## Plan before schedule generation, simulation or analysis

Freeze the A51 recurrent brain, A52 original steering and A54 sensory controller. Use 16 fresh seven-second simulations from rest, seeds 655001–655016 inclusive. No neural history is reused between trials. Pair both body controllers on each recording. Split each seed into independent NumPy SeedSequence child streams for schedule, initial drive and receptor stimulation. Alternate the two existing BPN pairings. At most two low-priority workers. Keep every seed and publish every schedule. No tuning or default changes.

Draw uniformly in 50 ms windows. Start strong odour at window 20–27, with random first side, then three or four consecutive strong epochs, each independently 8–12 windows long. Reverse dominant side at each boundary. Independently choose high/low Hz from (90,30), (100,20), (110,10) each epoch. After 3–6 windows of air present two 10-window weak epochs (60,40 Hz) in random order. Leave the remaining time unstimulated. Initial walking stimulus unchanged. Verify exact pulse streams, receptor sides, causal A51 weights, 140 windows, finite poses and independently reconstructed steering. Neither controller receives schedule information. Compare raw body yaw within each strong epoch with no lag correction. Count the initial choice separately from subsequent reversals. Report per-side and per-history results, ≥0.05 rad margins, missed or extra triggers and paired changes. The independent unit is the history.

### Pass criteria

Require all of the following for the sensory candidate. At least 85% correct reversals averaged equally across histories, ≥80% pooled in each direction, ≥12/16 histories with every reversal correct, ≥14/16 correct initial turns, and a mean paired reversal gain of at least five percentage points over the original filter. Require ≥15/16 histories with triggers exactly at every strong onset or switch and nowhere else. Require all upright (minimum sampled up ≥0.8), ≥15/16 physical pauses and ≥15/16 final recoveries. Require ≥12/16 full physical passes and median strong forward speed ≥90% of the original median.

For a full pass require upright, all strong turn signs, positive forward speed in the one second before strong onset, strong mean forward speed ≥1 mm/s and ≥50% of that baseline, final 500 ms before weak offset path ≤10% of baseline one-second path, and final second forward speed ≥50% of baseline. Use A52 midpoint heading throughout. Separately report confirmed neural stops and timely restarts using A49 criteria aligned to weak offset. No body-to-brain feedback or autonomous approach claim.

## Results

**The frozen sensory rule passed 11 of 12 criteria. The joint test failed.** Nine of 16 fresh histories passed every physical check against a requirement of 12. Six passed with the original filter. Neither controller received the randomized schedules. All 16 neural histories were distinct. The 40 reversals are repeated observations within those histories.

![Requested sides and turn outcomes in every randomized strong episode](phase2-a55-turns.png)

| Measure | Original | A54 sensory |
|---|---:|---:|
| Mean reversal accuracy, equal weight per history | 77.08% | 88.54% |
| Correct reversals pooled | 30/40 | 35/40 |
| Left reversals | 20/22 | 20/22 |
| Right reversals | 10/18 | 15/18 |
| Correct reversals ≥0.05 rad | 30/40 | 31/40 |
| Initial turns correct | 12/16 | 15/16 |
| Every reversal correct | 7/16 | 12/16 |
| Upright | 16/16 | 16/16 |
| Strong forward speed passed | 12/16 | 14/16 |
| Physical pause | 15/16 | 15/16 |
| Final progress | 15/16 | 15/16 |
| Median strong forward speed | 9.05 mm/s | 9.56 mm/s |
| All physical criteria | 6/16 | 9/16 |

The paired gain was 11.46 percentage points with equal history weights. Of 40 matched reversals, 29 succeeded under both rules, six improved, one regressed and four failed under both. The net gain was on right turns. Four sensory successes were smaller than 0.05 rad. At that stricter margin, left and right reversal counts were 18/22 and 13/18 respectively. The descriptive weak epochs had 10/16 left and 3/16 right signs correct with sensory steering versus 9/16 and 3/16 with original steering. The weak epochs include the intended pause.

The sensory controller triggered exactly at all 16 strong onsets and 40 switches, with no extras. Detection alone did not guarantee body rotation. Fifteen histories held a neural stop and restarted within a second (150–600 ms). Seed 655004 never held the required pause, so it cannot count as a restart. Neural counts are shared by both body replays.

### Seven histories missing a full sensory pass

| Seed | Observed failure |
|---|---|
| 655001 | Missed a right reversal with walking active in 2/9 windows. Strong speed was 5.30 mm/s against a 6.03 minimum. |
| 655003 | Missed the initial right turn with walking active in 1/11 windows. |
| 655004 | The raw target pointed left on aggregate during a right reversal. The physical pause also failed. |
| 655006 | Strong speed was 3.76 mm/s against a 4.72 minimum. |
| 655011 | Missed a left reversal by 0.020 rad despite walking in all 11 windows. This turn had succeeded with the original filter. |
| 655012 | Final speed was 2.80 mm/s against a 3.82 minimum. |
| 655015 | Missed consecutive left and right reversals. Neither epoch contained a walking command despite correct aggregate target signs. |

These observations highlight movement availability and turn magnitude as remaining issues. They do not establish the cause of each miss. The rule is hand-set and this is a paired replay of the same model under independent input noise. Body motion did not alter the odour. No default change or follow-up experiment.

### Verification and reproduction

Both workers initially hit a legacy pose comparison reserved for the output label original. Distinct paired output labels fixed the conflict. Both affected runs were repeated with the same recordings and settings. All 32 final traces passed timing, prefix, filter and pose checks. All eight tests across A51–A55 passed, including an independent yaw and speed reconstruction.

With PYTHONPATH=src run irregular.py in experiments/06_autonomy using .venv/bin/python for each seed 655001–655016. Run irregular_body.py for those seeds with .venv-body/bin/python and the trained 42c gait. Existing simulation outputs are skipped. Use .venv/bin/python for irregular_report.py, irregular_figure.py and pytest on irregular_checks.py. In the epoch table start and end are zero-based 50 ms window boundaries, side +1 means left and −1 right, and positive signed yaw means correct.

[Histories](phase2-a55-histories.csv) · [Schedules and turn measurements](phase2-a55-epochs.csv) · [Triggers](phase2-a55-events.csv) · [Decision criteria](phase2-a55-gates.csv) · [Body poses](phase2-a55-body.npz)
