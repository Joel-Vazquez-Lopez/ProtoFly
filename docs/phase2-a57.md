# A57 · Independent validation under longer, noisy odour sequences

## Plan before schedule generation, simulation or analysis

Freeze A51 sensory adaptation and inhibition, A54 sensory steering and the A56 sustained-drive start rule. Pair the A55 walking gate with A56 on the same recorded inputs, using the same body, reset, gait and steering. No forced movement. Run 16 new independent histories, seeds 657001–657016 inclusive, each from rest for 12 seconds (240 × 50 ms). Alternate the existing BPN pairings. Split each seed into four NumPy SeedSequence child streams for schedule, initial drive, rate noise and receptor pulses. No exclusions, resampling, tuning or default changes. At most two low-priority workers.

Draw strong onset uniformly at window 24–31, first side at random, then 8–11 consecutive strong epochs lasting 7–13 windows each (inclusive uniform draws). Reverse dominant side at each boundary. Independently draw nominal high/low rates from (90,30), (100,20), (110,10) Hz per epoch. After 3–7 air windows, present two 10-window weak epochs at 60/40 Hz in random order. Add independent Gaussian rate fluctuations (12 Hz standard deviation) on each side every stimulated 50 ms, clipped to 0–150 Hz, on top of stochastic receptor events. Leave air silent and retain the standard initial 500 ms walking drive. Score against the intended side even if noise reverses it. Save schedules and realized rates. The controllers see no schedule, side labels, time or future samples.

## Pass criteria

Use A56 thresholds as proportions for the larger number of reversals. Require ≥87.5% pooled correct strong reversals, ≥80% in each direction and ≥85% accuracy averaged equally over histories. Require ≥15/16 correct initial turns, all upright, ≥15/16 each physical pauses, physical recoveries and timely neural restarts after confirmed stops, ≥12/16 full physical passes and median strong forward speed ≥90% of the paired A55 median. All eleven gates must pass. Report paired gains and losses, margins ≥0.05 rad, first and last three reversals per history, steering resets, and all failed histories. Treat histories as independent units. A paired advantage is descriptive.

Use A55 physical criteria. Require correct yaw signs in every strong epoch without lag correction, minimum sampled upright ≥0.8, positive forward speed in the second before strong onset, mean strong forward speed ≥1 mm/s and ≥50% of pre-cue, path in the final 500 ms before weak offset ≤10% of the pre-cue one-second path, and final second speed ≥50% of pre-cue. Timely neural restart requires ≥12 pre-cue walking windows, zero in the ten preceding offset and a walking command within one second afterward. Check exact delivered input, bilateral weight history, paired steering, timing, pose validity and both walking rules. This is a body replay test with no feedback to the brain. No claim of learned navigation or communication.

## Results

**A56 failed independent validation. Three of eleven gates passed** (initial turns, final recovery and median speed ratio). None of the 16 histories met every physical criterion. Every A56 history had at least one missed reversal. This is a more demanding full-history test than A55, with 7–10 reversals per history instead of 2–3. The paired A55 walking rule is the appropriate comparison here.

![All strong turns on the same 16 fresh histories](phase2-a57-turns.png)

| Outcome | A55 walking | A56 sustained drive |
|---|---:|---:|
| Initial turns correct | 13/16 | 15/16 |
| Pooled reversals correct | 110/135 (81.5%) | 104/135 (77.0%) |
| Mean reversal accuracy across histories | 81.5% | 76.8% |
| Left reversals | 55/67 | 51/67 |
| Right reversals | 55/68 | 53/68 |
| Correct by ≥0.05 rad | 99/135 | 98/135 |
| First three reversals | 42/48 | 40/48 |
| Last three reversals | 36/48 | 32/48 |
| Median strong forward speed | 8.89 mm/s | 10.24 mm/s |
| Upright | 15/16 | 15/16 |
| Strong progress | 15/16 | 15/16 |
| Physical pause | 12/16 | 12/16 |
| Physical recovery | 16/16 | 15/16 |
| Confirmed neural stop | 12/16 | 11/16 |
| Qualified timely restart | 11/16 | 10/16 |
| Full physical pass | 2/16 | 0/16 |

### Interpreting the paired changes

Both rules used identical sensory steering. A56 gained eight reversals and lost fourteen. Both succeeded on 96 and both missed 17. Four histories improved in reversal accuracy, four worsened and eight tied. A56's median speed was 15.2% higher, but speed did not yield consistent directional gains.

In history 657014 the A56 body overturned (minimum upright component −0.979) and finished with almost zero forward speed. A56 scored 1/9 reversals against A55's 7/9 in that history. This single paired difference equals the aggregate six-turn deficit. The other gains and losses cancelled in the pooled count. No observations were excluded. The low drift of the overturned body met the numerical pause threshold, so the 12/16 pause count includes one immobilized body. A55 also failed the upright threshold once, in 657008 (minimum 0.585).

The controller reset once in each of the 151 strong epochs. It reset at the first sample in 128 epochs, including 113 of 135 reversals. Sixteen reversals triggered one window late and six triggered two windows late. One initial cue triggered three windows late. The 42 resets outside expected onset windows therefore comprise 23 delayed responses and 19 weak-epoch resets. The observations cannot isolate effects of noise from sequence length or establish the cause of the fall.

### Full A56 failure record

| Seed | Reversals correct | Additional failures beyond missed reversals |
|---|---:|---|
| 657001 | 7/8 | Initial turn |
| 657002 | 8/9 | None |
| 657003 | 6/7 | Physical pause and neural stop |
| 657004 | 9/10 | None |
| 657005 | 6/7 | None |
| 657006 | 6/8 | Physical pause and neural stop |
| 657007 | 7/9 | Pre-cue walking only 10/20, disqualifying restart |
| 657008 | 4/7 | Physical pause and neural stop |
| 657009 | 6/7 | Physical pause and neural stop |
| 657010 | 8/10 | None |
| 657011 | 9/10 | None |
| 657012 | 8/9 | None |
| 657013 | 4/8 | None |
| 657014 | 1/9 | Upright, progress, neural stop and final recovery |
| 657015 | 9/10 | None |
| 657016 | 6/7 | None |

All 11 confirmed A56 stops were followed by a walking command within one second. One lacked the pre-cue walking requirement. The main limitations are sustained coordination and physical stability. Keep defaults unchanged. No follow-up was run.

### Verification and reproduction

All 16 brain simulations and 32 mechanical replays completed. Nine tests across A51 and A54–A57 passed, including independent stepwise steering integration and movement reconstruction. Use PYTHONPATH=src. Run experiments/06_autonomy/noisy.py with .venv/bin/python for each seed 657001–657016, then noisy_body.py with .venv-body/bin/python for the same seeds. Existing simulation files are skipped. Run noisy_report.py, noisy_figure.py and pytest on noisy_checks.py using .venv/bin/python. Archives retain measured receptor and motor events and bilateral weights. The windows table records perturbed rates and reset flags. The epochs table records intended direction (+1 left, −1 right) and signed yaw in radians (positive is correct).

[Histories](phase2-a57-histories.csv) · [All epochs](phase2-a57-epochs.csv) · [Rates and steering resets](phase2-a57-windows.csv) · [Criteria](phase2-a57-gates.csv) · [Body poses](phase2-a57-body.npz)
