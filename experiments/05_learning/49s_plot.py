"""Render the saved body trajectories from 49s, 49t and 49w. Run with the brain environment."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

CASES = [("49o_DM1", "DM1"), ("49o_DM4", "DM4"), ("49o_broad", "Broad"),
         ("49r_DM1", "DM1 blend"), ("49r_DM4", "DM4 blend")]
INK = "#122e40"
COLOURS = ("#007d78", "#bf481c")


def plot(output, cases=CASES):
    fig, axes = plt.subplots(1, len(cases), figsize=(15, 5), facecolor="#f5f8fa")
    fig.subplots_adjust(left=.055, right=.985, bottom=.22, top=.75, wspace=.125)
    fig.text(.038, .885, "Where the simulated fly turned", fontsize=23, weight="bold", color=INK)
    fig.text(.038, .825, "Six trials per side  /  0.9 seconds each  /  Fixed sensory input",
             color="#466172", fontsize=13)
    handles = [Line2D([], [], color=colour, marker="o", lw=2, label=label)
               for colour, label in zip(COLOURS, ("Source on left", "Source on right"))]
    fig.legend(handles=handles, loc="upper right", bbox_to_anchor=(.978, .96),
               frameon=False, labelcolor=INK, fontsize=13, ncol=2)
    for k, (ax, (case, name)) in enumerate(zip(axes, cases)):
        data = np.load(f"results/exp49s_{case}.npz")["points"]
        relative = data[..., :2] - data[:, :, :1, :2]
        assert abs(relative[..., 1]).max() < 15 and relative[..., 0].max() < 20
        ax.set_xlim(-15, 15)
        ax.set_ylim(-2, 20)
        ax.set_aspect("equal")
        ax.set_xticks([-10, 0, 10], ["10 L", "0", "10 R"])
        ax.set_yticks([0, 5, 10, 15, 20])
        ax.tick_params(length=0, labelsize=10, colors="#476375", pad=5, labelleft=k == 0)
        ax.spines[:].set_visible(False)
        ax.grid(axis="y", color="#e2eaf0", linewidth=.8)
        ax.axvline(0, color="#97aeba", linewidth=1, linestyle="--")
        ax.set_title(name, loc="center", color=INK, weight="bold", fontsize=14, pad=12)
        for side, colour in enumerate(COLOURS):
            for trace in relative[:, side]:
                x, y = -trace[:, 1], trace[:, 0]
                ax.plot(x, y, color=colour, alpha=.62, lw=1.5)
                ax.scatter(x[-1], y[-1], color=colour, s=22, zorder=5, edgecolors="white", lw=.4)
        ax.scatter(0, 0, marker="^", color=INK, s=54, zorder=6)
    fig.text(.5, .15, "Lateral displacement (mm)", ha="center", fontsize=12, color=INK)
    fig.text(.038, .05, "Starts at the triangle, facing up. Dots mark final positions. "
             "The pass criterion uses heading change.",
             fontsize=11, color="#466172")
    axes[0].set_ylabel("Forward (mm)", color=INK, fontsize=12)
    fig.savefig(output, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    plot(Path("docs/49s-trajectories.png"))
    if Path("results/exp49s_49t_DM4.npz").exists():
        plot(Path("docs/49t-trajectories.png"), [
            ("49r_DM1", "DM1 · 20/4 Hz"), ("49t_DM1", "DM1 · 50/10 Hz"),
            ("49r_DM4", "DM4 · 20/4 Hz"), ("49t_DM4", "DM4 · 50/10 Hz"),
            ("49o_broad", "Broad control"),
        ])

    if Path("results/exp49s_49w_DM4.npz").exists():
        plot(Path("docs/49w-trajectories.png"), [
            ("49t_DM1", "DM1 · first run"), ("49w_DM1", "DM1 · fresh seeds"),
            ("49t_DM4", "DM4 · first run"), ("49w_DM4", "DM4 · fresh seeds"),
        ])
