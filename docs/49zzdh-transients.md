# 49zzdh · Does PAM spike timing distinguish matched taste panels?

## Plan before recording

Passively repeat the 32 contacts in 49zzbp and 49zzbs. Retain all contact event times locally at simulation resolution, with a public extract of all 307 PAM cells. No stimulation, graph or learning changes relative to the original panel protocols. Require original approach checks, exact early and late spike counts across all neurons, identical PAM ordering, MN9 counts and sampled PAM voltage traces. Reconcile exported spikes against both archived count windows, including silent cells.

Within each cohort compare paired LB3c and LB3d counts in ten nonoverlapping 100 ms bins starting at contact, and latency to the first spike in the first 200 ms, censored at 200 ms for silence. Score each neuron active anywhere across the two archives, each active annotated type, each hemisphere and the entire PAM population. Require the same bin, group and direction to pass in both cohorts. For counts require a mean difference ≥1 spike, ≥7/8 strict wins and ≥3/4 per initial reward. For earlier onset use ≥10 ms mean lead with the same win gates. Report both directions, ties as nonwins, one-cohort passes and replication. These are exploratory screens across multiple groups. No fitting or deployment.

If any result replicates, prioritize transfer against independent panel subsets. If none replicate, test whether ongoing spiking is largely shared at the start of contact before considering more elaborate readouts.

## Results

No count or first-spike comparison replicated. All 32 replays matched the archived approaches, early and late spike counts across the brain, MN9 counts, PAM order and sampled voltage. The 2,497 PAM events came from eight cells in PAM05, PAM06 and PAM08. Fourteen groups yielded 308 directional tests per cohort. In bp only, LB3d exceeded LB3c at 700–800 ms by 3.625 spikes across PAM and by 1.0 spike in PAM05, both in 7/8 histories. In bs these differences fell to 1.0 spike in 4/8 and 0.25 spike in 3/8 respectively. No group passed the latency test in either cohort. No timing rule was adopted.

Use the 49zzcy four recording commands with `--pam-events` replacing `--relay-voltage`. Run `.venv/bin/python experiments/05_learning/49zzdh_transients.py`. In the [summary](49zzdh-summary.csv), start −1 marks first-spike latency in ms, other starts mark count bins in ms, and direction +1 favors LB3c. [Event ticks at 0.1 ms](49zzdh-events.csv) · [Counts including silent cells](49zzdh-counts.csv) · [Onset comparison](49zzdi-onset.md)
