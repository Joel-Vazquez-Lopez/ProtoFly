"""49z. Plot the paired output test using saved traces."""
import argparse
from importlib import import_module

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

policy = import_module("49z_policy")
INK = "#13334b"
GREEN = "#00796d"
ORANGE = "#be4b21"


def totals(case):
    counts, _, _, _, targets = policy.read(case, policy.SEEDS[6:])
    return counts[..., targets].sum(axis=(0, 1, 3))


def plot(include_protection=False):
    base = totals("baseline")
    rows = [("count", "Fixed count rule"), ("local", "Conditional rule")]
    if include_protection:
        rows.append(("protect", "Shared KCs protected"))
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.7), sharey=True, facecolor="#f5f8fa")
    fig.subplots_adjust(left=.205, right=.97, top=.69, bottom=.23, wspace=.12)
    fig.text(.035, .884, "How much did the output response fall?", weight="bold", color=INK, fontsize=20)
    fig.text(.035, .79, "MBON spikes over 900 ms   /   6 held-out seeds × 2 source sides per odour",
             color="#48647a", fontsize=12)
    handles = [Line2D([], [], color=colour, marker="o", lw=0, label=label, markersize=8)
               for colour, label in ((GREEN, "Rewarded"), (ORANGE, "Unrewarded"))]
    fig.legend(handles=handles, loc="upper right", bbox_to_anchor=(.975,.965),
               frameon=False, labelcolor=INK, fontsize=12, ncol=2)
    for k, ax in enumerate(axes):
        name = ("DM1", "DM4")[k]
        ax.set_title(f"{name} rewarded", color=INK, fontsize=14, weight="bold", pad=10)
        ax.spines[:].set_visible(False)
        ax.set_ylim(len(rows)-.5, -.5)
        ax.set_yticks(range(len(rows)), [r[1] for r in rows])
        ax.tick_params(length=0, colors=INK, labelsize=11, pad=8)
        ax.set_xlim(-12, 86)
        ax.set_xticks([0,10,30,50,70], ["0","10%","30%","50%","70%"])
        ax.axvline(0, color="#bdcad3", linewidth=1)
        for x, col in ((10,ORANGE), (30,GREEN)):
            ax.axvline(x, color=col, linestyle="--", alpha=.55, linewidth=1)
        for j, (mode, _) in enumerate(rows):
            loss = 100 * (1 - totals(mode+"_"+name)/base)
            for offset, colour, value in ((-.145, GREEN, loss[k]), (.145, ORANGE, loss[1-k])):
                y = j + offset
                ax.plot([0, value], [y, y], color=colour, lw=3, alpha=.68)
                ax.scatter(value, y, color=colour, s=52, zorder=3)
                label = f"{value:.2f}%" if abs(value) >= .005 else "0%"
                ax.text(value+2.6, y, label, color=colour, weight="bold", va="center", fontsize=10)
    fig.text(.035, .066, "The criteria require at least 30% reduction for the rewarded odour and less than 10% change for the other. Negative values mean an increase.",
             color="#48647a", fontsize=10.5)
    fig.savefig("docs/49z-output.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--protect", action="store_true")
    plot(parser.parse_args().protect)
