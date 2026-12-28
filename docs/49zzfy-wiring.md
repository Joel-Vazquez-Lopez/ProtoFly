# 49zzfy · What connects PAM activity to the plastic edges?

## Plan before analysis

Reconstruct the archived 5,068 KC and 30 MBON sets, 15,535 plastic pairs and 307 PAM endpoints. Verify raw PAM contacts to either end of each plastic pair against 49j signed model weights, retaining zero-sign anatomy separately. Check the original ≥100 raw synapses per selected MBON type. Report each MBON and side, unique KCs and edge coverage for PAM contacts onto the MBON, onto the KC and onto both by the same PAM. Separate all anatomical contacts, nonzero model contacts and nonzero contacts from the cells firing in 49zzfs. Shared partners are a proximity proxy only. They are neither necessary nor sufficient evidence for compartmental modulation.

For a functional candidate require a recorded PAM that fires selectively by 49zzfs, a nonzero connection to the relevant MBON or KC, and a trace update that actually consumes PAM activity. Trace the code through the 49zzcs branch and verify every archived post-contact trace from the recorded bilateral detector, eligibility and pre-contact trace with no PAM term. Report any mismatch. If a candidate is absent, measure the consequences of the current KC-wide update across distinct output targets before altering the model.

## Results · anatomical coverage without a native update

The raw graph and archived model agreed on 1,830 PAM connections to these KCs or MBONs. 1,796 were positive and 34 had zero modeled weight. All 30 MBONs have a nonzero PAM input. Each selected type cleared the 100-synapse pooled threshold used in 49l_replay.py. This hand-set type criterion selects plastic outputs. It does not encode a compartment-specific dopamine mechanism.

| Target side | Plastic pairs | Same PAM at both ends (model) | Active PAM at either end | Same active PAM at both ends |
|---|---:|---:|---:|---:|
| Left | 7,226 | 448 | 2,195 | 48 |
| Right | 8,309 | 604 | 2,252 | 42 |

Active means any PAM spike in 112 recorded contacts. These sources reach ten MBONs directly. No PAM passed the 49zzfs selectivity criterion.

In 49zv_taste.py the two-spike branch runs 49zzco_fresh.simulate. The program compares late bilateral CB0573 counts to two and maps the resulting Boolean to 30 or zero for 49zw_omissions.update. All 156 traces matched exactly (127 positive, 29 negative). Each combines 0.6 times the prior trace with a signed, normalized chosen-minus-alternative KC vector after centering. There is no direct PAM term. Network activity could still influence observations indirectly. The rule also uses an engineered 49zzcg score and episode resets.

Run 49zzfy_wiring.py. [KC pairs](49zzfy-plastic.csv) · [PAM contacts](49zzfy-edges.csv) · [Coverage](49zzfy-coverage.csv)
