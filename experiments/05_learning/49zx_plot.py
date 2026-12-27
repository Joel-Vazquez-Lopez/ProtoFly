"""Show the intended odour, contact and taste response across the live episodes."""
import argparse
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np
import pandas as pd


def plot(tag):
    df = pd.read_csv(f"docs/{tag}-results.csv")
    ink, gray = "#14334a", "#607281"
    colors = ["#00786b", "#af491f"]
    fig, axes = plt.subplots(2, 1, figsize=(11, 6.7))
    fig.subplots_adjust(left=.085, right=.97, top=.775, bottom=.155, hspace=.55)
    fig.text(.055, .932, "One empty patch, then a change of reward", fontsize=20, color=ink, weight="bold")
    fig.text(.055, .874, "Both patches were empty in episode 5. The rewarded odour changed later, at the dashed divider.",
             fontsize=11, color=ink)
    top = max(60, df.mn9.max()*1.28)
    for i, ax in enumerate(axes):
        g = df[df.initial == i]
        boundary = 7.5+i
        for j, mid in enumerate([(.5+boundary)/2, (boundary+12.5)/2]):
            ax.text(mid, top*1.07, "DM1 rewarded" if i == j else "DM4 rewarded", ha="center",
                    weight="bold", color=colors[i^j])
        ax.axvspan(4.5, 5.5, color="#e1e9ed", zorder=-1)
        ax.axvline(boundary, color=ink, ls="--", lw=1.5)
        ax.axhline(30, color=gray, ls=":", lw=1.25, zorder=1)
        for r in g.itertuples():
            if r.contact < 0:
                ax.text(r.episode, 5, "Miss", ha="center", color=ink)
                continue
            ax.bar(r.episode, r.mn9, width=.6, color=colors[r.contact], zorder=2)
            ax.text(r.episode, r.mn9+top*.035, str(r.mn9), ha="center", color=ink, fontsize=9,
                    bbox=dict(facecolor="#e1e9ed" if r.episode == 5 else "white", edgecolor="none", pad=.5))
        ax.set_ylabel("MN9 spikes", color=ink)
        ax.set_xlim(.5, 12.5)
        ax.set_ylim(0, top)
        ax.set_xticks(np.arange(1,13))
        ax.tick_params(length=0, colors=ink)
        ax.spines[:].set_visible(False)
        ax.grid(axis="y", color="#eef2f5")
        ax.set_axisbelow(True)
    axes[1].set_xlabel("Episode", color=ink)
    fig.legend(handles=[Patch(color=colors[i], label=label+" reached") for i, label in enumerate(["DM1","DM4"])]
               + [Patch(color="#e1e9ed", label="Sugar withheld"),
                  Line2D([], [], color=gray, ls=":", label="Taste threshold (30)")],
               frameon=False, loc="lower center", ncol=4, labelcolor=ink, bbox_to_anchor=(.5, .012))
    fig.savefig(f"docs/{tag}-taste.png", dpi=150)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--kc", action="store_true")
    plot("49zza" if parser.parse_args().kc else "49zx")
