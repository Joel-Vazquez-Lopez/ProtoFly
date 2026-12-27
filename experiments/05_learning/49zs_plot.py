"""49zs. Plot all measured trajectories by starting layout."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd
from importlib import import_module

loop = import_module("49zl_loop")


def plot():
    df = pd.read_csv("docs/49zs-traces.csv")
    ink, grey = "#13334b", "#788c9a"
    colors = ["#00796d", "#a74820", grey]
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.8))
    fig.subplots_adjust(left=.07, right=.97, top=.79, bottom=.21, wspace=.12)
    fig.text(.055, .92, "Which odour does the fly approach?", color=ink, fontsize=20, weight="bold")
    fig.text(.055, .855, "Both odours active during movement   /   Two seeds per condition   /   Overlapping paths share the same destination",
             color=ink, fontsize=11)
    for layout, ax in enumerate(axes):
        for side in range(2):
            x, y = loop.sources(side)
            odor = side ^ layout
            color = colors[odor]
            ax.add_patch(plt.Circle((-y, x), 5, edgecolor=color, facecolor=color+"12", lw=1.6))
            ax.text(-y, x, ["DM1", "DM4"][odor], color=color, weight="bold", ha="center", va="center")
        for a in (0, 1, -1):
            trials = df[(df.layout == layout) & (df.assignment == a)]
            for _, t in trials.groupby("seed"):
                ax.plot([0, *(-t.y)], [0, *t.x], lw=3 if a >= 0 else 1.8,
                        ls="-" if a >= 0 else "--", color=colors[a], alpha=.9 if a >= 0 else 1)
                ax.scatter(-t.y.iloc[-1], t.x.iloc[-1], s=45 if a >= 0 else 12, color=colors[a])
        ax.scatter(0, 0, marker="^", s=85, color=ink, zorder=5)
        ax.set_aspect("equal")
        half = max(26, abs(df.y).max()+2)
        ax.set_xlim(-half, half)
        ax.set_ylim(min(-4, df.x.min()-2), max(22, df.x.max()+2))
        ax.set_title(("DM1 on the left", "DM4 on the left")[layout], color=ink, weight="bold", pad=10)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, colors=ink)
        ax.grid(color="#e6ebef", linewidth=.7)
        ax.set_axisbelow(True)
        ax.set_xlabel("Lateral displacement (mm)", color=ink)
    axes[0].set_ylabel("Forward displacement (mm)", color=ink)
    fig.legend(handles=[Line2D([], [], lw=2.5, color=colors[i], ls="--" if i == 2 else "-", label=label)
                        for i, label in enumerate(["DM1 rewarded", "DM4 rewarded", "Memory update disabled"])]
               + [Line2D([], [], color=ink, marker="^", ls="", label="Start")],
               loc="lower center", ncol=4, frameon=False, labelcolor=ink, bbox_to_anchor=(.5, .03))
    fig.savefig("docs/49zs-live.png", dpi=160)


if __name__ == "__main__":
    plot()
