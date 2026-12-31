"""A62. Show trend persistence, measured placement and body orientation."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from swing import BASE, MODES


def render():
    ink, teal, amber = "#1f3551", "#02746e", "#b9531c"
    fig, axes = plt.subplots(2, 2, figsize=(11, 6))
    fig.subplots_adjust(left=.095, right=.97, bottom=.12, top=.83, hspace=.55, wspace=.28)
    fig.text(.095, .93, "A62   /   From tilt sensing to foot placement", color=ink, size=17, weight="bold")
    p = pd.read_csv(BASE+"prediction.csv").groupby("state")[["samples", "hits"]].sum()
    a, b = axes[0]
    acc = 100*p.hits/p.samples
    a.barh(["Recovering", "Tipping"], acc, color=[ink, teal], height=.52)
    for i, v in enumerate(acc):
        a.text(v+2, i, f"{v:.1f}%", va="center")
    a.axvline(60, ls="--", color=amber)
    a.set(xlim=(0, 100), xlabel="Correct over next 5 ms (%)")
    a.set_title("Unadjusted walking", loc="left")
    f = pd.read_csv(BASE+"placement.csv")
    f = f[f.paired & (f["mode"]=="trend")]
    med = f.groupby("seed")["shift"].median()
    b.scatter(med.index-657000, med, color=teal, zorder=3)
    b.axhline(.01, ls="--", color=amber, label="Pooled target")
    b.axhline(0, color=ink, lw=.8)
    b.set(xlim=(.5, 16.5), xticks=[1, 4, 8, 12, 16], xlabel="History", ylabel="Median shift (mm)")
    b.set_title("Landing toward lean by history", loc="left")
    for mode, label, color in zip(MODES, ["Blend", "Trend", "Tilt alone"], [ink, teal, amber]):
        with np.load(BASE+mode+".npz") as f:
            for ax, seed in zip(axes[1], [657001, 657014]):
                t = np.arange(1, 12001)/1000
                ax.plot(t, f[f"{seed}_{mode}_up"], lw=.85, color=color, label=label)
                ax.set_title(f"History {seed}", loc="left")
                ax.set(xlim=(0, 12), ylim=(-1.1, 1.1), xlabel="Seconds", ylabel="Vertical up")
    zoom = axes[1, 1]
    zoom.set(xlim=(1.571, 1.62), ylim=(.73, .93), xticks=[1.58, 1.6, 1.614])
    for t, name in [(1.58, "Decision"), (1.60, "Stance")]:
        zoom.axvline(t, color=ink, ls=":", lw=.9)
        zoom.text(t+.0005, .744, name, size=9)
    for ax in axes[1]:
        ax.axhline(.8, color="#768392", ls="--", lw=.9)
    for ax in axes.flat:
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="x", color="#e4ebee")
        ax.set_axisbelow(True)
    fig.legend(*axes[1, 0].get_legend_handles_labels(), loc="upper right", ncol=3, frameon=False,
               bbox_to_anchor=(.98, .99))
    fig.savefig(BASE+"swing.png", dpi=170)


if __name__=="__main__":
    render()
