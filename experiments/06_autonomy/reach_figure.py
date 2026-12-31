"""A65. Index fall geometry and paired support rates for broad extension."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from reach import BASE, LEGS


def render():
    ink, rust, teal, grey = "#1f3551", "#b9531c", "#02746e", "#8e99a5"
    f = pd.read_csv(BASE+"fall.csv")
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.6))
    fig.subplots_adjust(left=.075, right=.97, bottom=.22, top=.75, wspace=.34)
    fig.text(.075, .91, "A65   /   Downward reach and ground support", color=ink, size=17, weight="bold")
    fig.text(.075, .835, "History 657014 at left and centre. Dashed lines mark the swing decision at 1580 ms.", color=ink)
    for ax, leg, title in zip(axes, ["lm", "rf"], ["Left middle", "Right front"]):
        h = f[f.leg==leg]
        for mode, color, label in [("original", ink, "Original"), ("selective", rust, "Selective"),
                                   ("broad", teal, "Broad")]:
            p = h[h["mode"]==mode]
            ax.plot(p.ms, p.gap, color=color, label=label, lw=2)
        ax.plot(p.ms, p.stable_median, color=grey, ls=":", lw=2, label="Stable median")
        ax.axvline(1580, color=grey, ls="--")
        ax.axhline(0, color=ink, lw=.7)
        ax.set(xlabel="Elapsed ms", xticks=[1570, 1580, 1590, 1600, 1610])
        ax.set_title(title, loc="left")
    axes[0].set_ylabel("Tarsal clearance (mm)")
    hi = max(a.get_ylim()[1] for a in axes[:2])
    for ax in axes[:2]:
        ax.set_ylim(-.03, hi)
    p = pd.read_csv(BASE+"summary.csv")
    q = p[p["mode"]=="broad"].set_index("group").loc[LEGS]
    ax = axes[2]
    y = np.arange(6)
    ax.barh(y-.18, 100*q.original_rate, .34, color=ink)
    ax.barh(y+.18, 100*q.rate, .34, color=teal)
    ax.set(yticks=y, yticklabels=[l.upper() for l in LEGS], ylim=(5.6, -.6),
           xlim=(0, 100), xlabel="Supported within 40 ms (%)")
    ax.set_title("Broad vs matched original", loc="left")
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#e2ecef")
        ax.set_axisbelow(True)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=4, frameon=False)
    fig.savefig(BASE+"reach.png", dpi=170, bbox_inches="tight")


if __name__=="__main__":
    render()
