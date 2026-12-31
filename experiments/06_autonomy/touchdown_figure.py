"""A63. Show when contact returns and how well landing posture is predicted."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from touchdown import BASE, LEGS


def render():
    ink, green, rust = "#1f3551", "#02746e", "#b9531c"
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.8))
    fig.subplots_adjust(left=.12, right=.965, bottom=.22, top=.78, wspace=.34)
    fig.text(.045, .92, "A63   /   Touchdown timing and posture", color=ink, size=17, weight="bold")
    cycles = pd.read_csv(BASE+"cycles.csv")
    c = cycles[(cycles["mode"]=="blend") & cycles.complete & cycles.before & (cycles.return_phase>=0)]
    hist = [np.histogram(c[c.leg==leg].return_phase, bins=np.arange(0, 101, 2))[0] for leg in LEGS]
    # Include the 100 ms endpoint in the final bin.
    freq = np.array(hist)
    pct = 100*freq/freq.sum(axis=1, keepdims=True)
    im = a.imshow(pct, extent=(0, 100, 5.5, -.5), aspect="auto", cmap="GnBu", vmin=0)
    a.axvline(40, color=rust, ls="--", lw=1.5)
    a.set(yticks=range(6), yticklabels=["Left front", "Left middle", "Left hind",
                                      "Right front", "Right middle", "Right hind"],
          xlabel="Walking ms since scheduled swing onset")
    a.set_title("First ground return in a stride", loc="left")
    bar = fig.colorbar(im, cax=fig.add_axes([.12, .079, .32, .022]), orientation="horizontal")
    bar.set_label("Share of observed returns per 2 ms bin (%)", size=9)
    p = pd.read_csv(BASE+"errors.csv")
    p = p[p.group=="leg"].set_index("label").loc[LEGS]
    y = np.arange(6)
    b.barh(y-.17, p.present, .32, color=ink, label="Present lean")
    b.barh(y+.17, p.forecast, .32, color=green, label="Forecast")
    b.set(yticks=y, yticklabels=[l.upper() for l in LEGS], ylim=(5.5, -.5),
          xlabel="Mean error in horizontal up vector")
    b.set_title("Prediction at actual contact", loc="left")
    b.legend(loc="upper center", bbox_to_anchor=(.5, -.20), ncol=2, frameon=False)
    b.spines[["top", "right"]].set_visible(False)
    fig.savefig(BASE+"timing.png", dpi=170, bbox_inches="tight")


if __name__=="__main__":
    render()
