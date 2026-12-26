"""All fresh 49zm paths. Lateral position is positive to the right in this figure."""
from importlib import import_module

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd

loop = import_module("49zl_loop")


def draw(tag):
    frame = pd.read_csv(f"results/exp49zm_{tag}.csv")
    ink, green, rust, grey = "#13334b", "#00796d", "#b35325", "#7d8b99"
    fig, axes = plt.subplots(2, 2, figsize=(10, 11))
    fig.subplots_adjust(left=.09, right=.97, top=.87, bottom=.10, wspace=.10, hspace=.23)
    fig.text(.055, .94, "First contact when the rewarded odour switches", color=ink,
             weight="bold", fontsize=18)
    fig.text(.055, .9, "Two separately sampled sources   /   Ten seed pairs per panel   /   Paths end at contact or 2.4 s",
             color=ink, fontsize=11)
    labels = ["DM1", "DM4"]
    for layout in range(2):
        for reward in range(2):
            ax = axes[layout, reward]
            trials = frame[(frame.layout == layout) & (frame.reward == reward)]
            for side in range(2):
                odor = side ^ layout
                x, y = loop.sources(side)
                color = green if odor == reward else grey
                ax.add_patch(plt.Circle((-y, x), 5, edgecolor=color, facecolor=color+"17", lw=1.5))
                ax.text(-y, x, labels[odor], ha="center", va="center", weight="bold", color=color)
            for arm, color, ls in [("frozen", rust, "--"), ("live", green, "-")]:
                for _, t in trials[trials.arm == arm].groupby("seed"):
                    ax.plot([0, *(-t.y)], [0, *t.x], color=color, alpha=.55, lw=1.6, ls=ls)
                    ax.scatter(-t.y.iloc[-1], t.x.iloc[-1], color=color, s=12)
            ax.scatter(0, 0, color=ink, marker="^", s=55, zorder=5)
            ax.set_aspect("equal")
            ax.set_xlim(-26, 26)
            ax.set_ylim(-8, 43)
            ax.set_xticks([-20, -10, 0, 10, 20])
            ax.set_yticks([-5, 0, 5, 10, 15, 20, 25, 30, 35, 40])
            ax.spines[:].set_visible(False)
            ax.tick_params(length=0, colors=ink)
            ax.grid(color="#e6ebef", linewidth=.7)
            ax.set_axisbelow(True)
            if not layout:
                ax.set_title(labels[reward]+" rewarded", color=ink, weight="bold", pad=10)
            else:
                ax.set_xlabel("Lateral displacement (mm)", color=ink)
            if not reward:
                ax.set_ylabel("Forward displacement (mm)", color=ink)
    fig.legend(handles=[Line2D([], [], color=green, lw=2, label="Live feedback"),
                        Line2D([], [], color=rust, lw=2, ls="--", label="Frozen input"),
                        Line2D([], [], color=ink, marker="^", ls="", label="Start")],
               loc="lower center", ncol=3, frameon=False, labelcolor=ink, bbox_to_anchor=(.5, .012))
    fig.savefig(f"docs/49zm-{tag}.png", dpi=160)


if __name__ == "__main__":
    draw("fresh")
