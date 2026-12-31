# A74 · Independent noisy histories

## Plan before generation

Create 16 new 12 s full recurrent A57-style brain recordings, seeds 674001–674016 in order, two low-priority workers. Keep A39 adaptation at 0.25, A51 bilateral gate, the two established connectivity pairings alternating by seed, and A57 generation unchanged except seed range and destination. Use the existing local model and inputs. No downloads. Each recording has its own independent schedule, initialization stream, rate noise and receptor events. The connectome and one of two pairings are reused. These recordings cannot test closed-loop odour approach.

Verify unique schedules and inputs, exact input replay, population and weight shapes, recorded rates, pulse counts and 240 windows including at least 20 clean-air windows at the end. No result-based selection or replacement. Do not inspect motor performance until the downstream candidate and pass criteria are locked in a separate protocol. Include all outcomes. Under the user's time limit, if the full panel cannot finish, report the completed consecutive seed pairs descriptively and make no validation claim.
