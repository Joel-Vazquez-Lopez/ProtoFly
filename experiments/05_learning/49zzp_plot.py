"""Show all physical contacts, with shared histories drawn only once."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import pandas as pd


def plot():
    df = pd.read_csv("docs/49zzp-results.csv")
    pairs = pd.read_csv("docs/49zzp-pairs.csv")
    ink, gray = "#173348", "#496171"
    colors = ["#00786b", "#ae481e", "#6f7d88"]
    fig, axes = plt.subplots(4, 1, figsize=(11.6, 8.3))
    fig.subplots_adjust(left=.18, right=.9, top=.79, bottom=.12, hspace=.45)
    fig.text(.045, .936, "What happened when the reward moved?", weight="bold", fontsize=21, color=ink)
    fig.text(.045, .89, "Numbers show the patch reached. Each history splits at the dashed line. Both branches start with the same memory.",
             fontsize=10.4, color=gray)
    for h, ax in enumerate(axes):
        g = df[df.history == h]
        s = int(g.switch.iloc[0])
        target = int(g.initial.iloc[0])
        k = pairs[(pairs.history == h) & (pairs.offset >= 2)]
        ax.axvspan(4.55, 5.45, color="#e2e8ef")
        ax.axvspan(s+1.55, s+3.45, color="#e2f2eb")
        ax.axvline(s-.5, color=gray, ls="--", lw=1.1)
        ax.plot([1,s-1], [.5,.5], lw=1.4, color="#c0ced4")
        for y in [0,1]:
            ax.plot([s-1,s,s+3], [.5,y,y], lw=1.4, color="#c0ced4")
        for r in g.itertuples():
            y = {"prefix":.5, "stay":1, "move":0}[r.arm]
            ax.scatter(r.episode, y, s=360, color=colors[r.contact], marker="o" if r.contact >= 0 else "x",
                       zorder=3)
            if r.contact >= 0:
                ax.text(r.episode, y, str(1+3*r.contact), ha="center", va="center",
                        weight="bold", color="white", fontsize=10, zorder=4)
        ax.text(.36, 1, f"Keep DM{1+3*target}", color=ink, va="center", ha="right", fontsize=10)
        ax.text(.36, 0, f"Move to DM{4-3*target}", color=ink, va="center", ha="right", fontsize=10)
        ax.text(.36, 1.94, f"History {h+1}", color=ink, ha="right", weight="bold")
        ax.text(13.85, .5, f"{k.paired.sum()}/2", va="center", color=ink, fontsize=14, weight="bold")
        ax.set_xlim(.5, 13.5)
        ax.set_ylim(-.48, 1.5)
        ax.set_yticks([])
        ax.set_xticks(range(1,14))
        ax.xaxis.tick_top()
        ax.tick_params(length=0, pad=5, colors=gray, labelsize=9)
        ax.spines[:].set_visible(False)
    fig.text(.18,.84,"Episode",color=gray,fontsize=10)
    fig.text(.944,.836,"Late pairs\ncorrect",ha="center",color=gray,fontsize=10)
    handles = [Line2D([], [], marker="o", color=colors[i], ls="", label=label)
               for i, label in enumerate(["DM1 reached", "DM4 reached"])]
    handles.extend([Patch(color="#e2e8ef", label="Sugar withheld"), Patch(color="#e2f2eb", label="Late comparison")])
    fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False, labelcolor=ink, bbox_to_anchor=(.5,.04))
    fig.savefig("docs/49zzp-contacts.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    plot()
