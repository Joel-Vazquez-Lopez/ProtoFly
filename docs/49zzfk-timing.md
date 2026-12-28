# 49zzfk · Do CB0499 arrivals precede CB0480 firing and dominate signed input?

## Plan before analysis

Use the 64 matched 49zzfj contacts and corrected fixed graph. Verify all recorded positive intermediates and final weights into left CB0480 against the graph, absence of plastic input and all archived counts. Shift spikes by the model's 1.8 ms delay. Only include spikes emitted after contact and arriving strictly before each 100 or 1,000 ms boundary. For right CB0499 require a first effective arrival strictly before the first CB0480 spike on ≥7/8 LB3c histories with ≥3/4 per initial reward for each cohort and panel subset at 100 ms. Treat silence and ties as failures. Also test whether the first difference between the two CB0499 arrival trains precedes the first difference in CB0480 emissions for LB3c with the same gates.

For each duration compare paired LB3c A minus B signed weighted arrivals for right CB0499, left CB0473, the remaining positive panel intermediates, all other excitation, all inhibition, total, and total without right CB0499. Require a positive mean and ≥7/8 strict wins with ≥3/4 per initial reward per cohort. Freeze the largest positive and negative contributors to the first 100 ms A minus B difference in co, excluding the two named roots, and report transfer to cs. Report the two early cs losses identified by 49zzfj. Measure CB0499 spike counts on both panels as a descriptive check. No causal inference from timing alone. If right CB0499 consistently arrives first, consider a direct edge control. If not, assess its role in later recruitment separately.

## Results · first arrival criterion failed

Right CB0499 arrived before the first CB0480 spike on A in 8/8 histories in both cohorts. On B this fell to 7/8 in co and 4/8 in cs. The first difference between subsets preceded the first output difference in 8/8 in both cohorts. The earlier difference could come from a shared upstream cause. CB0499 emitted 1–8 spikes early and 27–76 over one second for LB3c, zero for LB3d.

In cs histories 4 and 6 the 100 ms weighted emission contrasts were −7 and −73. CB0499 contributed +132 to each, CB0473 contributed 0 and −63, and the remaining panel relays contributed −139 and −142. After delay and inclusion of all signed inputs the contrasts became +461 and −510. History 2 also lost by 3. Other excitation contributed −447 in history 6. The leading other positive and negative contributors in co were right CB0920 (+221) and right CB0378 (−8.75). Both retained their signs in cs (+156 and −26.25).

Over one second, total signed arrivals favored A in all histories. Subtracting CB0499 arithmetically still gave 7/8 and 8/8 wins. This subtraction leaves all other spike trains unchanged and cannot predict a lesion.

Run 49zzfk_timing.py after 49zzfj. Times are 0.1 ms ticks with 10000 for no event. [Edges](49zzfk-edges.csv) · [Replay](49zzfk-replay.npz) · [Trials](49zzfk-trials.csv) · [Gates](49zzfk-summary.csv) · [Leaders](49zzfk-leaders.csv)
