"""Show clearance and signed contributions during the index restart."""
import matplotlib.pyplot as plt
import pandas as pd
from restart_lift import BASE, MODES


def render():
    ink, rust, teal, grey = "#1f3551", "#b9531c", "#02746e", "#78899e"
    f = pd.read_csv(BASE+"trace.csv").query("1545<=ms<=1614")
    fig, axes = plt.subplots(2, 2, figsize=(11, 6.8), sharex=True, sharey="row")
    fig.subplots_adjust(left=.095, right=.97, bottom=.16, top=.80, hspace=.36, wspace=.12)
    fig.text(.095, .92, "A66   /   How the feet rise at restart", color=ink, size=17, weight="bold")
    fig.text(.095, .86, "History 657014    •    Restart at 0 ms    •    Scheduled swing starts at +10 ms", color=ink)
    for col, (leg, title) in enumerate([("lm", "Left middle"), ("rf", "Right front")]):
        top, bottom = axes[:, col]
        h = f[f.leg==leg]
        for mode, color, label in zip(MODES, [ink, rust, teal], ["Original", "Half lift", "Re-entry"]):
            p = h[h["mode"]==mode]
            top.plot(p.ms-1550, p.gap, color=color, label=label, lw=2)
        top.plot(p.ms-1550, p.stable_gap, color=grey, ls=":", lw=2, label="Stable median")
        top.set_title(title, loc="left")
        p = h[h["mode"]=="original"]
        for field, color, label in [("translation", "#6b4698", "Thorax height"),
                                    ("rotation", "#dc8108", "Body rotation"),
                                    ("articulation", "#006e92", "Leg motion"),
                                    ("surface", grey, "Surface offset")]:
            bottom.plot(p.ms-1550, p[field], color=color, label=label, lw=2)
        bottom.set_xlabel("Milliseconds from restart")
        for ax in (top, bottom):
            ax.set_xlim(-5, 64)
            ax.axvline(0, color=grey, ls=":", lw=1)
            ax.axvline(10, color=grey, ls="--", lw=1)
            ax.axhline(0, color=ink, lw=.6)
            ax.spines[["top", "right"]].set_visible(False)
            ax.grid(axis="y", color="#e2ecef")
            ax.set_axisbelow(True)
    axes[0, 0].set_ylabel("Foot clearance (mm)")
    axes[1, 0].set_ylabel("Original contributions (mm)")
    for i, y in enumerate([.482, .006]):
        fig.legend(*axes[i, 0].get_legend_handles_labels(), loc="lower center",
                   bbox_to_anchor=(.52, y), ncol=4, frameon=False, fontsize=9)
    fig.savefig(BASE+"restart.png", dpi=170, bbox_inches="tight")


if __name__=="__main__":
    render()
