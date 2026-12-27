"""49zv. Display contact choices and the subsequent measured MN9 response."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import Patch


def plot():
    df = pd.read_csv("docs/49zv-results.csv")
    ink, faint = "#13334b", "#e7edf1"
    colors = ["#00796d", "#ac4923"]
    labels = ["DM1", "DM4"]
    fig, axes = plt.subplots(2, 1, figsize=(10, 6.8), sharex=True)
    fig.subplots_adjust(left=.1, right=.97, top=.785, bottom=.155, hspace=.45)
    fig.text(.055, .932, "Does the next choice follow the last taste?", fontsize=20, color=ink, weight="bold")
    fig.text(.055, .874, "Bar colour shows the patch reached. Height shows the feeding-neuron response after contact.",
             fontsize=11, color=ink)
    top = max(60, df.mn9.max()*1.25)
    for i, ax in enumerate(axes):
        g = df[df.initial == i]
        for j in (0, 1):
            ax.text(.25+.5*j, 1.06, "Sugar at "+labels[i^j], color=colors[i^j], weight="bold",
                    transform=ax.transAxes, ha="center", fontsize=11)
        ax.axvspan(4.5, 8.5, color="#f0f4f6", zorder=-2)
        ax.axvline(4.5, color=ink, lw=1.1)
        ax.axhline(30, color=ink, ls="--", lw=1.2, zorder=3)
        for r in g.itertuples():
            if r.contact < 0:
                ax.text(r.episode, 5, "Miss", ha="center", color=ink)
                continue
            ax.bar(r.episode, r.mn9, width=.63, color=colors[r.contact], zorder=2)
            ax.text(r.episode, r.mn9+top*.035, str(r.mn9), ha="center", color=ink, fontsize=10)
        ax.set_ylabel("MN9 spikes", color=ink)
        ax.set_xlim(.5, 8.5)
        ax.set_ylim(0, top)
        ax.set_xticks(np.arange(1,9))
        ax.tick_params(length=0, colors=ink, labelbottom=True)
        ax.spines[:].set_visible(False)
        ax.grid(axis="y", color=faint)
        ax.set_axisbelow(True)
    axes[1].set_xlabel("Episode", color=ink)
    fig.legend(handles=[Patch(color=colors[i], label=labels[i]+" reached") for i in (0, 1)]
               + [Line2D([], [], color=ink, ls="--", label="Update threshold (30 spikes)")],
               frameon=False, loc="lower center", ncol=3, labelcolor=ink, bbox_to_anchor=(.5, .012))
    fig.savefig("docs/49zv-taste.png", dpi=160)


if __name__ == "__main__":
    plot()
