# A81 · Can repeated sensory evidence preserve useful motor bursts?

## Plan before analysis

Use only the original A57 development recordings. A73 and A76 found that some strong reversals have missing walking and others lose positive yaw to opposing motor windows. A79 found signed motor responses for every 500 ms pulse after baseline subtraction. Test two causal decoders using completed samples. Neither sends a turn direction calculated from the odour difference to the body.

Use A71 walking and A72 restart mechanics. Require two successive windows of clear sensory contrast (total ≥1, normalized absolute contrast ≥0.4) agreeing in sign. Veto sets a conflicting raw DNa02 target to zero in the second and later such windows. Memory uses the same veto and, during those coherent windows, retains the latest compatible nonzero DNa02 target for up to three subsequent samples at 0.75 decay per sample if no compatible target replaces it. Clear stored targets on weak, absent or changed evidence. Neither creates a direction without prior motor spikes. Run the existing A54 filter with the resulting targets and normal resets. Walking is unchanged. This sensory sign gate is explicitly hand-set, with no schedule access, and is not evidence of learned steering.

Before body testing require at least five more positive walking-filter sums across the 135 strong reversals than A72, neither side below A72, no loss of initial directions and identical commands to A72 in silent windows for raw target and walking. Record veto counts, memory substitutions and all sign flips. Only advance passing arms if enough time remains. Body criteria, if tested, are all ten A72 gates, ≥118/135 correct, no directional count decrease from 54 left and 59 right, and ≥4 full physical histories. Report historical gates and small positive angles. No application to A74, no tuning from that panel and no default changes.

## Command result

Veto alone rose from 112 to 116 positive walking sums with one extra left and three extra right. It missed the five-gain threshold. Memory reached 117 with one extra left and four extra right. No sign changed from correct to wrong. Both retained 14/16 initial directions and the same walking and silent raw targets. Of 101 affected memory windows, 80 blocked a conflicting target and 55 reused a burst, with 34 doing both. Only memory advanced to simulation.

[Command signs](phase2-a81-screen.csv) · [Changed targets](phase2-a81-substitutions.csv)

## Physical result

**Missed the primary target.** Memory achieved 115/135 against 118 required, with 55/67 left and 60/68 right. Against the guard alone it gained five and lost three. Seven correct turns were below 0.05 rad. All ten mechanical gates passed. All 16 stayed upright, paused, advanced and recovered, 15 started correctly, 15 had timely sequences, and 41/48 late turns were correct. Median speed was 10.058 mm/s. Full passes rose from one to four. A57 mean accuracy barely passed at 85.03%. Its pooled accuracy (85.19%) and complete histories (4/16) failed. See [A82](phase2-a82.md) for the persistence test. This is a development result with a hand-set sensory sign rule.

[Histories](phase2-a81-histories.csv) · [Gates](phase2-a81-gates.csv) · [Epochs](phase2-a81-epochs.csv) · [Restarts](phase2-a81-restarts.csv) · [Body](phase2-a81-memory.npz)
