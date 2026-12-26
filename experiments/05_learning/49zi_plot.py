"""Plot all full-strength observations relative to starting pose."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D


def relative(points):
    delta = points[..., :2]-points[..., :1, :2]
    angle = points[..., :1, 2]
    forward = delta[..., 0]*np.cos(angle)+delta[..., 1]*np.sin(angle)
    right = delta[..., 0]*np.sin(angle)-delta[..., 1]*np.cos(angle)
    return right, forward


def plot():
    with np.load("results/exp49zi_points.npz") as data:
        points = data["points"]
    ink, green, rust = "#13334b", "#00796d", "#be4b21"
    fig, axes = plt.subplots(1, 2, figsize=(10, 5.7))
    fig.subplots_adjust(left=.085, right=.97, top=.77, bottom=.19, wspace=.16)
    fig.text(.055, .92, "A stronger turn brings the fly closer", fontsize=20, weight="bold", color=ink)
    fig.text(.055, .862, "Full-strength stimulus   /   900 ms delayed action   /   Both odours and all ten seeds",
             fontsize=11, color=ink)
    for j, ax in enumerate(axes):
        goal = 15*(2*j-1)
        ax.set_title(("Left source", "Right source")[j], color=ink, weight="bold")
        ax.set_aspect("equal")
        ax.set_xlim((-18, 5) if not j else (-5, 18))
        ax.set_ylim(-2, 19)
        ax.set_xticks(np.arange(-15, 6, 5) if not j else np.arange(-5, 16, 5))
        ax.set_yticks([0, 5, 10, 15])
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, colors=ink)
        ax.grid(color="#e6ebef", linewidth=.7)
        ax.set_axisbelow(True)
        ax.set_xlabel("Lateral displacement (mm)", color=ink)
        for o in (0, 1):
            for case, color in [(2-o, rust), (1+o, green)]:
                x, y = relative(points[0, case, :, j, o])
                ax.plot(x.T, y.T, color=color, alpha=.5, lw=2.2)
                ax.scatter(x[:, -1], y[:, -1], s=28, color=color)
        ax.scatter(0, 0, marker="^", s=85, color=ink, zorder=5)
        ax.scatter(goal, 0, marker="*", s=190, color=ink, zorder=5)
    axes[0].set_ylabel("Forward displacement (mm)", color=ink)
    fig.legend(handles=[Line2D([], [], color=green, lw=3, label="Matched reward"),
                        Line2D([], [], color=rust, lw=3, label="Opposite reward"),
                        Line2D([], [], color=ink, marker="^", ls="", label="Start"),
                        Line2D([], [], color=ink, marker="*", ms=11, ls="", label="Evaluation point")],
               loc="lower center", ncol=4, frameon=False, labelcolor=ink, bbox_to_anchor=(.5, .012))
    fig.savefig("docs/49zi-paths.png", dpi=160)


if __name__ == "__main__":
    plot()
