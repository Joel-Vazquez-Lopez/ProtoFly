"""Plot actual contact geometry and net horizontal moment before A61 events."""
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull
from leg_report import BASE, FALLS, STABLE, LEGS, supported


def render():
    ink, coral, teal = "#18364a", "#b44128", "#007972"
    plt.rcParams.update({"text.color": ink, "axes.labelcolor": ink,
                         "xtick.color": ink, "ytick.color": ink, "font.size": 10})
    fig, axes = plt.subplots(2, 3, figsize=(11, 6), height_ratios=(1.35, 1))
    fig.subplots_adjust(left=.085, right=.965, bottom=.14, top=.80, hspace=.36, wspace=.28)
    fig.text(.085, .93, "Ground contact before the first loss of balance", size=18, weight="bold")
    fig.text(.085, .875, "Top view at −1 ms   •   Cross marks projected mass centre   •   Dashed outline joins outer contacts")
    with np.load(BASE+"blend.npz") as blend, np.load(BASE+"ramp.npz") as ramp:
        for col, event in enumerate(FALLS.itertuples()):
            end = event.unstable_ms
            def series(f, key):
                a = f[key+"samples"]
                a = a[(a[:, 0] >= end-50) & (a[:, 0] < end)]
                loads = a[:, 4:].reshape(50, 6, 6).sum(axis=1)
                return a[-1, 1:3], np.linalg.norm(loads[:, 3:5], axis=1)
            key = f"{event.seed}_{event.mode}_"
            f = blend if event.mode == "blend" else ramp
            centre, net = series(f, key)
            p = f[key+"points"]
            p = p[p[:, 0] == end-1]
            xy = p[:, 2:4]-centre
            top, bottom = axes[:, col]
            top.set_title(f"{event.mode.title()}  ·  {event.seed}  ·  {end} ms", weight="bold", size=11)
            if len(xy) >= 3 and np.linalg.matrix_rank(xy-xy[0]) == 2:
                edge = ConvexHull(xy).vertices
                top.plot(*xy[np.r_[edge, edge[0]]].T, "--", color="#90a5ae", lw=1.2)
            top.scatter(*xy.T, s=22, color=teal, zorder=3)
            for i, name in enumerate(LEGS):
                leg = xy[p[:, 1] == i]
                if len(leg):
                    top.annotate(name.upper(), leg.mean(axis=0), xytext=(4, 5),
                                 textcoords="offset points", size=9)
            top.scatter(0, 0, marker="x", s=65, color=teal if supported(xy) else coral, lw=2)
            top.set(xlim=(-2.5, 2.5), ylim=(-2.5, 2.5), aspect="equal")
            ref = [series(blend, f"{s}_blend_")[1] for s in STABLE]
            x = np.arange(-50, 0)
            bottom.plot(x, net, color=coral, lw=1.6, label="Fall history")
            bottom.plot(x, np.median(ref, axis=0), color=ink, lw=1.35, label="Stable Blend median")
            bottom.set(xlim=(-50, 0), ylim=(0, None))
            for ax in (top, bottom):
                ax.spines[:].set_visible(False)
                ax.set_axisbelow(True)
                ax.grid(color="#e4ebee")
    for ax in axes[1]:
        ax.set_ylim(0, max(a.get_ylim()[1] for a in axes[1]))
    axes[0, 0].set_ylabel("World y offset (mm)")
    axes[0, 1].set_xlabel("World x offset (mm)")
    axes[1, 0].set_ylabel("Horizontal moment\n(model units)")
    axes[1, 1].set_xlabel("Time before threshold (ms)")
    fig.legend(*axes[1, 0].get_legend_handles_labels(), loc="lower center", ncol=2, frameon=False)
    fig.savefig(BASE+"contacts.png", dpi=170)


if __name__ == "__main__":
    render()
