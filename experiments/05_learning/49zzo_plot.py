"""Plot the measured paired contacts after keeping or moving sugar."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import pandas as pd


def plot():
    df = pd.read_csv("docs/49zzo-results.csv")
    ink, gray = "#14334a", "#627583"
    colors = ["#00786b", "#af491f", "#687987"]
    fig, axes = plt.subplots(2, 1, figsize=(10, 5.8))
    fig.subplots_adjust(left=.20, right=.95, top=.75, bottom=.16, hspace=.88)
    fig.text(.055, .917, "Did the fly follow the sugar?", fontsize=21, color=ink, weight="bold")
    fig.text(.055, .85, "Each pair starts with the same memory and neural seed. Numbers show which patch the fly reached.",
             fontsize=10.6, color=ink)
    for i, ax in enumerate(axes):
        g = df[df.initial == i]
        ax.axvspan(-.48, .48, color="#e5edf1")
        ax.axvspan(1.52, len(g)-.52, color="#ebf6f1")
        ax.text(-.5, 1.83, ["DM1","DM4"][i]+" rewarded before the test", color=ink, weight="bold")
        ax.text(len(g)-.5, 1.83, "Late comparison", ha="right", color=gray, fontsize=10)
        for y, prefix in enumerate(["switch_", ""]):
            desired = int(g[prefix+"sugar"].iloc[0])
            for x, val in enumerate(g[prefix+"contact"]):
                ax.scatter(x, y, s=440, color=colors[val], marker="o" if val >= 0 else "x")
                if val >= 0:
                    ax.text(x, y, str(1+3*val), ha="center", va="center", color="white", weight="bold")
            ax.text(-.6, y, ("Moved to " if y == 0 else "Kept on ") + ["DM1","DM4"][desired],
                    ha="right", va="center", fontsize=11, color=ink)
        ax.set_xlim(-.5, len(g)-.5)
        ax.set_ylim(-.5, 1.5)
        ax.set_yticks([])
        ax.set_xticks(range(len(g)), ["First contact"] + [f"Episode {e}" for e in g.episode.iloc[1:]])
        ax.tick_params(length=0, colors=ink, pad=6)
        ax.spines[:].set_visible(False)
    fig.legend(handles=[Line2D([], [], marker="o", ls="", color=colors[i], label=label+" reached")
                        for i, label in enumerate(["DM1", "DM4"])],
               frameon=False, loc="lower center", ncol=2, labelcolor=ink)
    fig.savefig("docs/49zzo-contacts.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    plot()
