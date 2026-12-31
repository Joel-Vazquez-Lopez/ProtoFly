"""A64. Show support latency, offset retention and directional placement."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from support import BASE, MODES


def render():
    ink, rust, teal = "#1f3551", "#b9531c", "#02746e"
    colors = [ink, rust, teal]
    requests = pd.read_csv(BASE+"requests.csv")
    pairs = pd.read_csv(BASE+"pairs.csv")
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.7))
    fig.subplots_adjust(left=.085, right=.97, bottom=.22, top=.75, wspace=.34)
    fig.text(.085, .91, "A64   /   Holding a correction until support", color=ink, size=17, weight="bold")
    fig.text(.085, .835, "Dashed lines mark scheduled stance during continuous walking and the placement target.", color=ink)
    for mode, color, label in zip(MODES, colors, ["Original", "Timed", "Load"]):
        q = requests[(requests["mode"]==mode) & requests.eligible]
        t = q.loc[q.success, "support_ms"].to_numpy()
        a.step(np.arange(76), 100*np.bincount(t, minlength=76).cumsum()/len(q),
               where="post", label=label, lw=2, color=color)
    a.axvline(30, color="#8294a0", ls="--")
    a.set(xlim=(0, 75), ylim=(0, 102), xlabel="Elapsed ms after request", ylabel="Requests supported (%)")
    a.set_title("First confirmed load", loc="left")
    a.legend(frameon=False, loc="lower right")
    for mode, color in zip(MODES[1:], colors[1:]):
        p = pairs[pairs["mode"]==mode]
        for late, marker in [(False, "o"), (True, "s")]:
            x = p[p.late==late]["shift"].to_numpy()
            if len(x):
                i = MODES.index(mode)-1
                y = 2*i+int(late)
                lo, med, hi = np.quantile(x, [.25, .5, .75])
                b.plot([lo, hi], [y, y], color=color, lw=3)
                b.scatter(med, y, marker=marker, color=color, s=70, zorder=3)
    b.axvline(.01, color="#8294a0", ls="--")
    b.axvline(0, color=ink, lw=.7)
    b.set(ylim=(3.6, -.6), yticks=range(4), yticklabels=["Timed <30", "Timed ≥30", "Load <30", "Load ≥30"],
          xlabel="Shift toward request (mm)")
    b.set_title("Matched shift at support", loc="left")
    for ax in (a, b):
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#e2ecef")
        ax.set_axisbelow(True)
    fig.text(.085, .06, "Right panel shows median and middle 50% by elapsed ms to support, relative to original at its own support time.", color=ink, size=9)
    fig.savefig(BASE+"support.png", dpi=170, bbox_inches="tight")


if __name__=="__main__":
    render()
