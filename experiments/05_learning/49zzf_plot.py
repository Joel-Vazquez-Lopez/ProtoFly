"""Show all contacts across the matched zero, standard and stronger arms."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd


def plot(fresh=False):
    normal, strong = [pd.read_csv(f"docs/{name}-results.csv") for name in ("49zzc", "49zzf")]
    if fresh:
        transfer = pd.read_csv("docs/49zzh-results.csv")
    ink = "#16344b"
    colors = ["#00786b", "#af491f", "#687987"]
    fig, axes = plt.subplots(2, 1, figsize=(10, 6.4 if fresh else 5.5))
    fig.subplots_adjust(left=.18, right=.97, top=.765, bottom=.16, hspace=.61)
    fig.text(.05, .91, "Which patch did the fly reach?", fontsize=20, color=ink, weight="bold")
    subtitle = ("Two seed sets, each with a matched control. Both patches were empty in episode 5."
                if fresh else "Each column uses the same seed across arms. Both patches were empty in episode 5.")
    fig.text(.05, .844, subtitle,
             fontsize=11, color=ink)
    for i, ax in enumerate(axes):
        g = normal[normal.initial == i]
        h = strong[strong.initial == i]
        labels = ["4× modulation", "1× modulation", "No update"]
        rows = [h.contact, g.contact, g.control_contact]
        if fresh:
            k = transfer[transfer.initial == i]
            labels = ["Fresh · learning", "Fresh · control", "First · learning", "First · control"]
            rows = [k.contact, k.control_contact, h.contact, h.control_contact]
            ax.axhline(1.5, color="#b9c9d1", lw=1, zorder=-1)
        boundary = 7.5+i
        for j, mid in enumerate([(.5+boundary)/2, (boundary+12.5)/2]):
            ax.text(mid, len(rows)-.36, ["DM1 target", "DM4 target"][i^j], ha="center",
                    weight="bold", color=colors[i^j])
        ax.axvspan(4.5, 5.5, color="#e1e9ed")
        ax.axvline(boundary, color=ink, ls="--", lw=1.2)
        for y, row in enumerate(rows):
            for x, val in enumerate(row, 1):
                ax.scatter(x, y, s=145, color=colors[val], marker="o" if val >= 0 else "x")
                if val >= 0:
                    ax.text(x, y, str(1+3*val), ha="center", va="center", color="white", fontsize=8, weight="bold")
        ax.set_xlim(.5, 12.5)
        ax.set_ylim(-.5, len(rows)-.5)
        ax.set_yticks(range(len(labels)), labels)
        ax.set_xticks(range(1, 13))
        ax.tick_params(length=0, colors=ink, pad=6)
        ax.spines[:].set_visible(False)
    axes[1].set_xlabel("Episode", color=ink)
    fig.legend(handles=[Line2D([], [], marker="o", ls="", color=colors[i], label=label+" reached")
                        for i, label in enumerate(["DM1", "DM4"])]
               + [Line2D([], [], color=ink, ls="--", label="Reward moved")],
               frameon=False, loc="lower center", ncol=3, labelcolor=ink)
    fig.savefig("docs/49zzh-contacts.png" if fresh else "docs/49zzf-contacts.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    plot()
    from pathlib import Path
    if Path("docs/49zzh-results.csv").is_file():
        plot(fresh=True)
