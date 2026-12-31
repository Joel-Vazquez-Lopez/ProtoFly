# A74 · Independent noisy histories

## Plan before generation

Create 16 new 12 s full recurrent A57-style brain recordings, seeds 674001–674016 in order, two low-priority workers. Keep A39 adaptation at 0.25, A51 bilateral gate, the two established connectivity pairings alternating by seed, and A57 generation unchanged except seed range and destination. Use the existing local model and inputs. No downloads. Each recording has its own independent schedule, initialization stream, rate noise and receptor events. The connectome and one of two pairings are reused. These recordings cannot test closed-loop odour approach.

Verify unique schedules and inputs, exact input replay, population and weight shapes, recorded rates, pulse counts and 240 windows including at least 20 clean-air windows at the end. No result-based selection or replacement. Do not inspect motor performance until the downstream candidate and pass criteria are locked in a separate protocol. Include all outcomes. Under the user's time limit, if the full panel cannot finish, report the completed consecutive seed pairs descriptively and make no validation claim.

## Result

Completed all 16 histories, 674001–674016, with no replacements. Each has 240 windows of 50 ms. The schedules and noisy bilateral rate arrays are distinct. Regeneration matches the stored schedules, rates and applied event counts per window. The files retain counts for applied events, so the archive alone cannot verify individual input event identities. The recorded left and right receptor spike times reproduce the pooled counts. All recordings were used in [A75](phase2-a75.md). See [the first recording](phase2-a74-674001.npz) and [input checks](../experiments/06_autonomy/independent.py).
